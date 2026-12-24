import duckdb

# Query a file directly, with the types stated
print(duckdb.sql("""
    SELECT site_id, count(*) AS visits
    FROM read_csv('sites.csv', types = {'site_id': 'TEXT', 'country': 'TEXT'})
    GROUP BY site_id
    HAVING count(*) > 1
"""))
