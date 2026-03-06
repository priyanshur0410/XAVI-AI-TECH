from fastapi import FastAPI,HTTPException
from db import conn

app = FASTAPI()
@app.POST ("/checkout")

def checkout(user_id:int,product_id:int,quantity:int):
    cur =conn.cursor()
    try:
        conn.autocommit=False
        total=0

        cur.execute("BEGIN")
        cur.execute("SELECT stock FROM products WHERE id=%s FOR UPDATE",(product_id)
    
        )
        product=cur.fetchone()
        if not products:
            raise HTTPException(status_code=400,detail="Product not found")
        price ,stock=product

        if stock< quantity:
            raise HTTPException(status_code=400,detail="NO Enough Stock")
        total+=price*quantity
        cur.execute(
            "UPDATE products SET stock=stock -%s WHERE id =%s",
            (quantity,product_id,total)
        )
        cur.execute(
            "INSERT INTO orders(user_id,product_id,quantity) VALUES(%s,%s,%S)",(user_id, product_id,qunatity)

        )

        conn.commit()

        return {"message":"ORDER SUCCESSFUL"}
    


    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=400,detail=str)




