"""
Model xử lý Bán hàng POS tại Quầy & Quản lý Tồn kho (POS & Inventory Model)
Phụ trách: Tịnh (Data Architect / Thiết kế & Vận hành CSDL 3NF)
"""
from .db_connection import get_db, log_audit


class PosInventoryModel:
    @staticmethod
    def create_pos_order(items, payment_method="CASH", customer_note="Đơn quầy"):
        if not items:
            return {"status": "error", "message": "Giỏ hàng rỗng, vui lòng chọn ít nhất 1 món!"}, 400

        conn = get_db()
        cursor = conn.cursor()

        total_amount = 0
        validated_items = []
        item_names = []

        for it in items:
            p_id = int(it.get("product_id"))
            qty = int(it.get("quantity", 1))
            cursor.execute(
                "SELECT id, name, sale_price, stock_quantity FROM products WHERE id = ?",
                (p_id,),
            )
            p = cursor.fetchone()
            if not p:
                conn.close()
                return {"status": "error", "message": f"Sản phẩm ID #{p_id} không tồn tại!"}, 400
            if p["stock_quantity"] < qty:
                conn.close()
                return {
                    "status": "error",
                    "message": f"Món '{p['name']}' chỉ còn tồn {p['stock_quantity']} (không đủ {qty})!",
                }, 400

            line_price = p["sale_price"] * qty
            total_amount += line_price
            validated_items.append(
                {
                    "product_id": p_id,
                    "quantity": qty,
                    "unit_price": p["sale_price"],
                    "line_price": line_price,
                    "name": p["name"],
                }
            )
            item_names.append(f"{qty}x {p['name']}")

        cursor.execute(
            """
            INSERT INTO pos_orders (shift_id, staff_id, total_amount, payment_method, payment_status)
            VALUES (1, 3, ?, ?, 'PAID')
            """,
            (total_amount, payment_method),
        )
        order_id = cursor.lastrowid

        for vit in validated_items:
            cursor.execute(
                """
                INSERT INTO pos_order_items (order_id, product_id, quantity, unit_price, item_type)
                VALUES (?, ?, ?, ?, 'SELL')
                """,
                (order_id, vit["product_id"], vit["quantity"], vit["unit_price"]),
            )
            cursor.execute(
                "UPDATE products SET stock_quantity = stock_quantity - ? WHERE id = ?",
                (vit["quantity"], vit["product_id"]),
            )

        summary_str = ", ".join(item_names)
        log_audit(
            conn,
            3,
            "POS_ORDER",
            "pos_orders",
            order_id,
            f"Nhân viên tạo đơn POS #{order_id} ({customer_note}): [{summary_str}]. Thu {payment_method}: {total_amount:,.0f}đ.",
        )
        conn.commit()
        conn.close()

        return {
            "status": "success",
            "message": f"Tạo đơn hàng POS #{order_id} thành công! Đã in hóa đơn: {total_amount:,.0f}đ.",
            "order_id": order_id,
            "total_amount": total_amount,
            "items_summary": summary_str,
        }, 200
