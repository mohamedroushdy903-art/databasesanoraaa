"""Run with the bundled runtime. All writes are confined to memory."""
from server import *
DB_TEST=sqlite3.connect(':memory:')
DB_TEST.row_factory=sqlite3.Row
for part in ['DDL','DML']:
    DB_TEST.executescript((ROOT/f'database_{part}.sql').read_text(encoding='utf-8'))
db=DB_TEST
def call(a,t='',**kw):
    with db:
        db.execute('BEGIN IMMEDIATE')
        return action(db,a,kw,t)
def reject(fn):
    try:
        fn()
    except (ValueError,sqlite3.IntegrityError):
        return
    raise AssertionError('Invalid operation accepted')
def scalar(q):
    return db.execute(q).fetchone()[0]
def deny(q):
    def run():
        with db:
            db.execute(q)
    reject(run)

customer,other,admin=[call('login',email=k+'@sonora.test',password='Sonora!26')['token'] for k in ('nour','omar','admin')]
reject(lambda:call('promo',customer,code='ILLEGAL',percent=20))
reject(lambda:call('signup',email='NOUR@sonora.test',name='Nobody',password='ABCDEFGH'))
reject(lambda:call('cart',customer,id=1,qty=-1))
reject(lambda:call('cart',customer,id=5,qty=1))
reject(lambda:call('promo',admin,code='HIGH',percent=101))
print('PASS: login, roles, unique emails, quantity and promo validation')
for q in ["UPDATE products SET stock=-1","UPDATE products SET price=0","INSERT INTO cart VALUES(2,999,1)","INSERT INTO cart VALUES(2,1,99)","INSERT INTO promos VALUES('BAD',0,1)","UPDATE promos SET percent=70","UPDATE lines SET qty=2","INSERT INTO purchases(product,supplier,qty) VALUES(1,1,5)"]:
    deny(q)
print('PASS: direct SQL constraints, references and protected history')
call('cart',customer,id=1,qty=1)
call('cart',customer,id=4,qty=3)
call('cart',other,id=4,qty=3)
reject(lambda:call('quote',customer,promo='OLD20'))
quote=call('quote',customer,promo='WAVE15')
assert quote['net']==1393660
payload=dict(address='Main street 1',promo='WAVE15',net=quote['net'],basket=[[1,1,349900],[4,3,429900]])
def snapshot():
    return list(db.iterdump())
before=snapshot()
reject(lambda:call('pay',customer,method='Decline test',**payload))
assert before==snapshot()
print('PASS: 15% discount and full rollback after payment failure')
call('pay',other,method='Demo wallet',address='Other street',net=1289700,basket=[[4,3,429900]])
before=snapshot()
reject(lambda:call('pay',customer,method='Demo card',**payload))
assert before==snapshot()
assert scalar('SELECT count(*) FROM cart WHERE customer=2')==2
assert scalar('SELECT stock FROM products WHERE id=4')==0
assert len(call('state',customer)['orders'])==2
print('PASS: competing carts, no partial deductions, customer isolation')
call('buy',admin,id=4,qty=7)
reject(lambda:call('buy',admin,id=4,qty=7))
call('receive',admin,id=2)
reject(lambda:call('receive',admin,id=2))
deny("UPDATE purchases SET received=CURRENT_TIMESTAMP WHERE id=2")
assert scalar('SELECT stock FROM products WHERE id=4')==7
call('pay',customer,method='Demo card',**payload)
assert scalar('SELECT stock FROM products WHERE id=4')==4
assert scalar('SELECT count(*) FROM cart')==0
db.execute('UPDATE products SET price=999 WHERE id=1')
db.commit()
assert scalar('SELECT net FROM totals WHERE id=5')==quote['net']
assert sum(r['revenue'] for r in call('state',admin)['sales'])==scalar('SELECT sum(net) FROM totals')
assert not db.execute('pragma foreign_key_check').fetchall()
assert scalar('pragma integrity_check')=='ok'
print('PASS: single receipt, successful checkout, historical prices, revenue and integrity')
