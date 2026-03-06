from fastapi import FASTAPI,HTTPException
from db import conn

app = FASTAPI()
@app.POST ("/checkout")

def checkout(user_id:int,product_id:int,quantity:int):
    cur =conn.cursor()
    try:
        cur.execute("BEGIN")
        cur.execute("SELECT stock FROM products WHERE id=%s FOR UPDATE",(product_id)
    
        )
        product=cur.fetchone()
        if not products:
            raise HTTPException(status_code=400,detail="Product not found")
        stock=product[0]

        if stock< quantity:
            raise HTTPException(status_code=400,detail="NO Enough Stock")
        cur.execute(
            "UPDATE products SET stock=stock -%s WHERE id =%s",
            (quantity,product_id)
        )
        cur.execute(
            "INSERT INTO orders(user_id,product_id,quantity) VALUES(%s,%s,%S)",(user_id, product_id,qunatity)

        )

        conn.commit()

        return {"message":"ORDER SUCCESSFUL"}
    


    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=400,detail=str)




