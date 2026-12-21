PRAGMA foreign_keys=ON;
BEGIN;
INSERT INTO users VALUES
(1,'Store Admin','admin@sonora.test','1631cc1bd32cee93112c8a0e924a6490:5c3adbebed233db82cfface93948309c44c29400fab8c4f0235164ec69198328','','admin'),
(2,'Nour Ali','nour@sonora.test','1c975753eb7f011a2ad389f2a7a5698c:93ae5d5cbc7922a5a7b4d2879e38b3a2bd3530c8b718f0cff52909c394e486ee','12 Sea Road, Alexandria','customer'),
(3,'Omar Adel','omar@sonora.test','40df7a9584e7747ee1bb0088e2d34a47:4bdcdd2e6082d0fd209bb1a518dcd4cbbc03e399dfe9c8d8ba4a9904c32a7c08','15 Nile Street, Cairo','customer');
INSERT INTO suppliers VALUES(1,'Delta Audio'),(2,'Cairo Hi-Fi'),(3,'North Coast Sound');
INSERT INTO products VALUES
(1,'Pulse Pro','Headphones',1,349900,17,5,1),
(2,'Ember Mini','Speakers',8,219900,5,4,2),
(3,'Airwave Duo','Earbuds',7,189900,23,6,3),
(4,'Studio Blush','Headphones',2,429900,3,3,1),
(5,'Orbit 360','Speakers',6,329900,0,5,2),
(6,'Monitor One','Headphones',5,119900,14,5,3),
(7,'Atlas Shelf','Speakers',3,599900,9,2,2),
(8,'Quiet Core','Headphones',4,269900,12,3,1),
(9,'Retro 72','Headphones',0,159900,8,2,3);
INSERT INTO promos VALUES('WAVE15',15,1),('HELLO10',10,1),('OLD20',20,0);
INSERT INTO orders VALUES
(1,2,datetime('now','-5 days'),'12 Sea Road, Alexandria','WAVE15','Demo card','DEMO-101'),
(2,3,datetime('now','-2 days'),'15 Nile Street, Cairo',NULL,'Demo wallet','DEMO-102'),
(3,2,datetime('now','-1 day'),'12 Sea Road, Alexandria','HELLO10','Demo card','DEMO-103');
INSERT INTO lines VALUES(1,1,1,349900),(1,2,1,219900),(2,3,2,189900),(3,3,1,189900);
INSERT INTO purchases(product,supplier,qty) VALUES(5,2,20);
COMMIT;
