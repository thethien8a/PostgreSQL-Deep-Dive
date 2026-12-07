-- TPC-H-inspired exercises on local shop dataset; not official TPC-H benchmark.
SELECT p.category, sum(i.quantity*i.unit_price) revenue FROM shop.order_items i JOIN shop.products p USING(product_id) JOIN shop.orders o USING(order_id) WHERE o.status='paid' GROUP BY p.category ORDER BY revenue DESC;
SELECT date_trunc('month',o.created_at) AS month, count(DISTINCT o.order_id),sum(i.quantity*i.unit_price) FROM shop.orders o JOIN shop.order_items i USING(order_id) GROUP BY 1 ORDER BY 1;
