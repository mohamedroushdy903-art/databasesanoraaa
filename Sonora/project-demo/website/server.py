"""Sonora • Python 3.11+ / SQLite, no third-party dependencies."""
import hashlib, hmac, json, re, secrets, sqlite3, time, webbrowser, sys, os
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from http.cookies import SimpleCookie
from contextlib import closing

WEB = Path(__file__).resolve().parent
ROOT = WEB.parent
DB = Path(os.environ.get('SONORA_DB', ROOT/'shop.db'))
tokens = {}

def connect():
    db = sqlite3.connect(DB,timeout=10)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    return db

def initialize():
    if not DB.exists():
        with closing(connect()) as db:
            for part in ('DDL','DML'):
                db.executescript((ROOT/f'database_{part}.sql').read_text(encoding='utf8'))

def check(test, msg):
    if not test:
        raise ValueError(msg)

def digest(password, salt):
    return salt+':'+hashlib.pbkdf2_hmac('sha256',password.encode(),salt.encode(),600000).hex()

def action(db, a, data, token):
    sql = db.execute
    def rows(q,*args):
        return [dict(r) for r in sql(q,args)]
    def field(k,lo=1,hi=60):
        v=data.get(k,'')
        check(isinstance(v,str) and lo<=len(v.strip())<=hi,'Check '+k)
        return v.strip()
    def num(k,lo=1,hi=2147483647):
        v=str(data.get(k,''))
        check(re.fullmatch('[0-9]{1,10}',v) and lo<=int(v)<=hi,'Check '+k)
        return int(v)
    uid,expiry=tokens.get(token,(0,0))
    if expiry<time.time():
        uid=0
    user=sql('SELECT id,name,email,address,role FROM users WHERE id=?',(uid,)).fetchone()
    admin=user and user['role']=='admin'
    if a=='state':
        out=dict(offer=bool(sql("SELECT 1 FROM promos WHERE code='WAVE15' AND active=1").fetchone()),user=dict(user) if user else None,
                 products=rows('SELECT * FROM products ORDER BY id'),cart=[],orders=[])
        if admin:
            out.update(suppliers=rows('SELECT * FROM suppliers'),promos=rows('SELECT * FROM promos'),
                purchases=rows('SELECT b.*,p.name,s.name vendor FROM purchases b JOIN products p ON p.id=b.product JOIN suppliers s ON s.id=b.supplier ORDER BY b.id DESC'),
                sales=rows('SELECT date(placed) day,count(*) orders,sum(gross) gross,sum(gross-net) discount,sum(net) revenue FROM totals GROUP BY day ORDER BY day DESC'),
                top=rows('SELECT u.name,u.email,count(*) orders,sum(t.net) spent FROM totals t JOIN users u ON u.id=t.customer GROUP BY u.id ORDER BY spent DESC'),
                best=rows('SELECT p.name,sum(l.qty) units,sum(l.qty*l.unit_price) gross FROM lines l JOIN products p ON p.id=l.product GROUP BY p.id ORDER BY units DESC'),
                usage=rows('SELECT p.code,count(t.id) uses,coalesce(sum(t.gross-t.net),0) saved,coalesce(sum(t.net),0) revenue FROM promos p LEFT JOIN totals t ON t.promo=p.code GROUP BY p.code ORDER BY uses DESC'))
        elif user:
            out['cart']=rows('SELECT product,qty FROM cart WHERE customer=?',uid)
            out['orders']=rows('SELECT * FROM totals WHERE customer=? ORDER BY id DESC',uid)
            for o in out['orders']:
                o['lines']=rows('SELECT p.name,l.qty,l.unit_price FROM lines l JOIN products p ON p.id=l.product WHERE order_id=?',o['id'])
        return out
    if a=='logout':
        tokens.pop(token,None)
        return {'token':''}
    if a in ('login','signup','profile'):
        email=field('email',5,120).lower()
        check(re.fullmatch(r'[^\s@]+@[^\s@.]+(?:\.[^\s@.]+)+',email),'Invalid email')
        if a=='profile':
            check(user,'Please sign in')
            sql('UPDATE users SET name=?,email=?,address=? WHERE id=?',(field('name',2),email,field('address',5,180),uid))
            return {}
        password=field('password',8,100)
        if a=='signup':
            uid=sql('INSERT INTO users(name,email,password) VALUES(?,?,?)',(field('name',2),email,digest(password,secrets.token_hex(16)))).lastrowid
        else:
            r=sql('SELECT id,password FROM users WHERE email=?',(email,)).fetchone()
            check(r and hmac.compare_digest(r['password'],digest(password,r['password'][:32])),'Incorrect email or password')
            uid=r['id']
        tokens.pop(token,None)
        new=secrets.token_urlsafe(32)
        tokens[new]=(uid,time.time()+28800)
        return {'token':new}
    check(user,'Please sign in again')
    if a in ('cart','quote','pay'):
        check(not admin,'Customer account required')
        if a=='cart':
            pid,q=num('id'),num('qty',0,99)
            if q:
                sql('INSERT INTO cart VALUES(?,?,?) ON CONFLICT(customer,product) DO UPDATE SET qty=excluded.qty',(uid,pid,q))
            else:
                sql('DELETE FROM cart WHERE customer=? AND product=?',(uid,pid))
            return {}
        items=rows('SELECT product,qty,price,stock FROM cart JOIN products ON product=id WHERE customer=? ORDER BY product',uid)
        check(items,'Empty cart')
        code=field('promo',0,16).upper() or None
        rate=0
        if code:
            result=sql('SELECT percent FROM promos WHERE code=? AND active=1',(code,)).fetchone()
            check(result,'Code is inactive or unknown')
            rate=result[0]
        total=sum(i['qty']*i['price'] for i in items)
        net=(total*(100-rate)+50)//100
        if a=='quote':
            return dict(net=net,rate=rate)
        check(data.get('basket')==[[i['product'],i['qty'],i['price']] for i in items] and data.get('net')==net,'Cart or price changed. Refresh and review.')
        method=field('method')
        check(method in ['Demo wallet','Demo card','Decline test'],'Unknown payment method')
        order=sql('INSERT INTO orders(customer,address,promo,method,receipt) VALUES(?,?,?,?,?)',
            (uid,field('address',5,180),code,'Demo card' if method=='Decline test' else method,secrets.token_hex(8))).lastrowid
        for i in items:
            sql('INSERT INTO lines VALUES(?,?,?,?)',(order,i['product'],i['qty'],i['price']))
        check(method!='Decline test','Payment declined. Your cart is safe.')
        sql('DELETE FROM cart WHERE customer=?',(uid,))
        return {'order':order}
    check(admin,'Admin access required')
    if a=='product':
        price=field('price',1,10)
        check(re.fullmatch(r'[0-9]{1,7}(\.[0-9]{1,2})?',price),'Invalid price')
        from decimal import Decimal
        category=field('category')
        check(category in ['Headphones','Speakers','Earbuds'],'Invalid category')
        values=(field('name',2),category,num('photo',0,8),int(Decimal(price)*100),num('stock',0,1000000),num('threshold',0,999999),num('supplier'))
        check(1<=values[3]<=100000000,'Invalid price')
        if data.get('id'):
            check(sql('UPDATE products SET name=?,category=?,photo=?,price=?,stock=?,threshold=?,supplier=? WHERE id=? AND stock=?',values+(num('id'),num('previous',0,1000000))).rowcount,'Stock changed. Refresh.')
        else:
            sql('INSERT INTO products(name,category,photo,price,stock,threshold,supplier) VALUES(?,?,?,?,?,?,?)',values)
    elif a=='buy':
        pid=num('id')
        check(sql('INSERT INTO purchases(product,supplier,qty) SELECT id,supplier,? FROM products WHERE id=? AND stock<=threshold',(num('qty',1,10000),pid)).rowcount,'Only low stock can be reordered')
    elif a=='receive':
        check(sql('UPDATE purchases SET received=CURRENT_TIMESTAMP WHERE id=? AND received IS NULL',(num('id'),)).rowcount,'No open order')
    elif a=='promo':
        code=field('code',3,16).upper()
        check(re.fullmatch('[A-Z0-9]+',code),'Use letters and digits only')
        sql('INSERT INTO promos(code,percent) VALUES(?,?)',(code,num('percent',1,90)))
    elif a=='toggle':
        check(sql('UPDATE promos SET active=1-active WHERE code=?',(field('code'),)).rowcount,'Unknown code')
    else:
        raise ValueError('Unknown operation')
    return {}

class Handler(BaseHTTPRequestHandler):
    def send(self,body,mime,status=200,cookie=None):
        self.send_response(status)
        self.send_header('Content-Type',mime)
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Content-Type-Options','nosniff')
        if cookie is not None:
            self.send_header('Set-Cookie',f'sonora={cookie}; HttpOnly; SameSite=Lax; Path=/')
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path=self.path.split('?')[0]
        if path=='/':
            return self.send((WEB/'index.html').read_bytes(),'text/html; charset=utf-8')
        if re.fullmatch('/img/[0-8].jpg',path):
            return self.send((WEB/path[1:]).read_bytes(),'image/jpeg')
        if path=='/font.woff2':
            return self.send((WEB/'font.woff2').read_bytes(),'font/woff2')
        if '--cloud' in sys.argv and path in ('/Sonora.zip','/report.pdf','/ERD.pdf','/Source.zip'):
            f=ROOT.parent.parent/'output'/path[1:]
            if f.is_file():
                return self.send(f.read_bytes(),'application/pdf' if path.endswith('pdf') else 'application/zip')
        self.send_error(404)

    def do_POST(self):
        status,cookie=200,None
        try:
            n=int(self.headers.get('Content-Length',0))
            check(0<n<16000 and self.headers.get('Content-Type')=='application/json','Invalid request')
            data=json.loads(self.rfile.read(n))
            check(isinstance(data,dict),'Invalid input')
            c=SimpleCookie(self.headers.get('Cookie','')).get('sonora')
            with closing(connect()) as db, db:
                db.execute('BEGIN IMMEDIATE')
                result=action(db,self.path[1:],data,c.value if c else '')
                cookie=result.pop('token',None)
        except sqlite3.IntegrityError as e:
            msg=str(e)
            result={'error':'Already exists or pending' if 'UNIQUE' in msg else msg}
            status=409
        except (ValueError,sqlite3.Error,RecursionError) as e:
            status,result=400,{'error':str(e)}
        self.send(json.dumps(result).encode(),'application/json',status,cookie)

if __name__=='__main__':
    initialize()
    cloud='--cloud' in sys.argv
    server=ThreadingHTTPServer(('0.0.0.0',3000) if cloud else ('127.0.0.1',0),Handler)
    url='http://127.0.0.1:'+str(server.server_port)
    print('Sonora running at',url,' • Keep this window open.'.replace('•','-'),flush=True)
    if not cloud:
        webbrowser.open(url)
    server.serve_forever()
