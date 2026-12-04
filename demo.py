import sqlite3

with sqlite3.connect(":memory:") as db:
    db.executescript("""
    create table decisions(id integer primary key, account text, at integer);
    create table features(id integer primary key, account text, measured integer,
      available integer, utilization integer);
    insert into decisions values (1,'A',10),(2,'A',14),(3,'B',14);
    insert into features values (1,'A',5,6,30),(2,'A',8,12,70),(3,'A',15,16,99);
    """)
    rows = db.execute("""
    select d.id, (
      select f.utilization from features f where f.account=d.account
        and f.measured<=d.at and f.available<=d.at
      order by f.measured desc,f.available desc,f.id desc limit 1
    ) as utilization from decisions d order by d.id
    """).fetchall()
    assert rows == [(1,30),(2,70),(3,None)]
    for row in rows:
        print(*row, sep=" | ")
