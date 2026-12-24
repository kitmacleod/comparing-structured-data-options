SELECT * FROM 'sites.csv';

-- Say what the columns are, and which codes mean "missing"
SELECT * FROM read_csv('sites.csv',
    types = {
        'site_id': 'TEXT', 'country': 'TEXT',
        'visited': 'DATE', 'temp_c': 'DOUBLE'
    },
    nullstr = ['', '-999']
);
