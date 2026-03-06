import psycopg2

conn=psycopg2.connect{
    database="Shop",
    user="priyanshu",
    password="password123",
    host="localhost",
    port="5432"
}

conn.autocommit =False