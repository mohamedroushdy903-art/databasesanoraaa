# Sonora Audio | E-Commerce Order Processing System

Alexandria National University, Fall 2026. AI tools generated the website code, SQL scripts and ERD. Group ID and individual roles remain to be recorded.

## Windows 10/11 x64

1. Extract **all** of Sonora.zip to a writable folder, e.g. Documents. Keep the runtime and website folders together.
2. Open project-demo and double-click **Windows.bat**. No package manager, Internet or administrator rights are required. Python 3.12.10 x64 and SQLite are bundled. If the browser does not open, use the local address printed in the console.
3. Keep the console open. Close it to stop the server. Sign in again after a restart. Purchases, profiles and carts persist in shop.db.
4. Double-click **Check.bat** to test the backend in memory. Expect five PASS lines. This never modifies shop.db.
5. To start a fresh demo, close every server window and move shop.db to a backup folder. Reopening Windows.bat rebuilds the database from the SQL files.

For the smaller source archive, install Python 3.11+ with SQLite 3.37+ and run `python website/server.py` from the project folder. For tests run `python website/check.py`. The two batch files need the runtime directory in the full Windows archive.

## Guided demo

- Sign in → Customer (nour@sonora.test) or Admin (admin@sonora.test). Password for both is **Sonora!26**. A second customer is omar@sonora.test. Quick buttons assume unchanged login addresses. These are shared sample credentials, suitable only for a private demo. Use fictional details only.
- C1. Create an account. Edit name, email and address via the header. Sign out and back in. A duplicate email is rejected.
- C2–C3. Search for Pulse, filter by category and sort by price. Orbit 360 starts sold out. Add Pulse Pro twice and decrease to one. Close and reopen the cart.
- C4–C5. Apply OLD20 (inactive), then WAVE15. Press Apply before paying. One Pulse Pro costs EGP 2,974.15 after discount. Choose Decline test, check cart and stock, then pay by Demo wallet. Open Orders via the parcel icon and verify the receipt. The payment is simulated. No real card data is requested.
- A1. Sign out and choose Admin. Add a product with stock 2 and threshold 3. Edit the price. Search by name and filter Low stock.
- A2–A3. Reorder 7 units. Stock stays at 2 until Suppliers → Receive → Confirm receipt. Stock becomes 9. The same delivery cannot be confirmed twice. There is also an initial pending order for Orbit 360.
- A4. Create SUMMER25 at 25%, disable it, then try applying it as a customer. Codes are case-insensitive at entry. The percentage is permanent for historical accuracy.
- A5. Open all five Reports tabs. Compare net sales, customer spending, units sold, pending deliveries and discounts with your actions. All dates are UTC. Reload to see changes from other sessions.

## Design and files

- report.pdf includes a screen guide. Report.html and screens/ are its editable local version. ERD.svg opens in any modern browser. ERD.pdf is the printable diagram. ERD.mmd is editable Mermaid source.
- database_DDL.sql creates eight STRICT tables, indexes, triggers and the totals view. database_DML.sql seeds fictional records including 3 paid orders, 9 products and 3 suppliers. Run DDL then DML only on a new database. Enable PRAGMA foreign_keys=ON for each new SQLite connection.
- website/server.py runs the HTTP API, sessions, server checks and checkout transaction. website/index.html contains the responsive client. website/check.py exercises the backend directly. All storefront assets are local.
- Photo sources are listed in photos.txt (Unsplash). Manrope is bundled under website/OFL.txt. The embedded Windows runtime is from https://www.python.org/ftp/python/3.12.10/python-3.12.10-embed-amd64.zip with runtime/LICENSE.txt.
- A purchase covers one product with one full receipt. One successful payment per customer order. The cart does not reserve inventory. The demo has no shipping integration, real gateway or public production security. Sessions expire after eight hours or server restart.
- The assignment asks for a GitHub repository named project-<group-id> and individual contributions. The demo folder name is provisional. Never upload a live database, actual credentials or personal data. Check.bat covers logic and SQL, not Windows compatibility.
