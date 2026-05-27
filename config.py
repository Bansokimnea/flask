import pymysql
def get_db():
    cursor = pymysql.connect(
        host='127.0.0.1',
        user='root',
        passwd='',   # empty password
        database='my_db',
        cursorclass=pymysql.cursors.DictCursor,
        port=3307
    )
    return cursor