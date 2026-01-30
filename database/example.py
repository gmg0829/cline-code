"""
数据库操作示例
展示如何使用 PostgreSQL、MySQL、Oracle 数据库操作模块
"""

# ============================================
# PostgreSQL 示例
# ============================================
def example_postgres():
    """PostgreSQL 操作示例"""
    from postgres import PostgresDB
    
    # 创建数据库连接
    db = PostgresDB(
        host='localhost',
        port=5432,
        database='test_db',
        user='postgres',
        password='your_password'
    )
    db.connect()
    
    # 1. 创建表（使用原生SQL）
    db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(100),
            age INTEGER
        )
    """)
    
    # 2. 插入数据 (Create)
    user_id = db.create('users', {
        'name': '张三',
        'email': 'zhangsan@example.com',
        'age': 25
    })
    print(f"插入用户，ID: {user_id}")
    
    # 批量插入
    db.create('users', {
        'name': '李四',
        'email': 'lisi@example.com',
        'age': 30
    })
    
    # 3. 查询数据 (Read)
    # 查询所有用户
    all_users = db.read('users')
    print(f"所有用户: {all_users}")
    
    # 条件查询
    young_users = db.read('users', where='age < 28')
    print(f"年轻用户: {young_users}")
    
    # 指定列和排序
    user_names = db.read('users', columns='name, age', order_by='age DESC')
    print(f"用户姓名(按年龄排序): {user_names}")
    
    # 限制返回数量
    limited_users = db.read('users', limit=5)
    print(f"前5个用户: {limited_users}")
    
    # 4. 更新数据 (Update)
    updated_count = db.update('users', {'age': 26}, 'name = %s', ('张三',))
    print(f"更新行数: {updated_count}")
    
    # 5. 删除数据 (Delete)
    deleted_count = db.delete('users', 'age > 100')
    print(f"删除行数: {deleted_count}")
    
    # 关闭连接
    db.close()


# ============================================
# MySQL 示例
# ============================================
def example_mysql():
    """MySQL 操作示例"""
    from mysql import MySQLDB
    
    # 创建数据库连接
    db = MySQLDB(
        host='localhost',
        port=3306,
        database='test_db',
        user='root',
        password='your_password'
    )
    db.connect()
    
    # 1. 创建表
    db.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            price DECIMAL(10, 2),
            stock INT
        )
    """)
    
    # 2. 插入数据 (Create)
    product_id = db.create('products', {
        'name': '笔记本电脑',
        'price': 5999.99,
        'stock': 100
    })
    print(f"插入产品，ID: {product_id}")
    
    # 3. 查询数据 (Read)
    all_products = db.read('products')
    print(f"所有产品: {all_products}")
    
    # 条件查询
    cheap_products = db.read('products', where='price < 1000')
    print(f"低价产品: {cheap_products}")
    
    # 4. 更新数据 (Update)
    updated = db.update('products', {'stock': 50}, 'id = %s', (1,))
    print(f"更新行数: {updated}")
    
    # 5. 删除数据 (Delete)
    deleted = db.delete('products', 'stock = 0')
    print(f"删除行数: {deleted}")
    
    db.close()


# ============================================
# Oracle 示例
# ============================================
def example_oracle():
    """Oracle 操作示例"""
    from oracle import OracleDB
    
    # 创建数据库连接
    db = OracleDB(
        host='localhost',
        port=1521,
        service_name='orcl',
        user='system',
        password='your_password'
    )
    db.connect()
    
    # 1. 创建表
    db.execute("""
        CREATE TABLE orders (
            id NUMBER PRIMARY KEY,
            customer_name VARCHAR2(100),
            order_date DATE,
            total_amount NUMBER(10, 2)
        )
    """)
    
    # 2. 插入数据 (Create)
    order_id = db.create('orders', {
        'customer_name': '王五',
        'order_date': '2024-01-15',
        'total_amount': 1500.00
    })
    print(f"插入订单，ID: {order_id}")
    
    # 3. 查询数据 (Read)
    all_orders = db.read('orders')
    print(f"所有订单: {all_orders}")
    
    # 条件查询
    big_orders = db.read('orders', where='total_amount > 1000')
    print(f"大额订单: {big_orders}")
    
    # 4. 更新数据 (Update)
    updated = db.update('orders', {'total_amount': 2000}, 'id = :id', {'id': 1})
    print(f"更新行数: {updated}")
    
    # 5. 删除数据 (Delete)
    deleted = db.delete('orders', 'total_amount < 100')
    print(f"删除行数: {deleted}")
    
    db.close()


# ============================================
# 使用便捷函数
# ============================================
def example_convenience_functions():
    """使用便捷函数创建连接"""
    from postgres import connect as pg_connect
    from mysql import connect as mysql_connect
    from oracle import connect as oracle_connect
    
    # PostgreSQL
    db = pg_connect(
        host='localhost',
        database='test_db',
        user='postgres',
        password='pass'
    )
    users = db.read('users')
    print(f"PostgreSQL用户: {users}")
    db.close()
    
    # MySQL
    db = mysql_connect(
        host='localhost',
        database='test_db',
        user='root',
        password='pass'
    )
    products = db.read('products')
    print(f"MySQL产品: {products}")
    db.close()
    
    # Oracle
    db = oracle_connect(
        host='localhost',
        service_name='orcl',
        user='system',
        password='pass'
    )
    orders = db.read('orders')
    print(f"Oracle订单: {orders}")
    db.close()


# ============================================
# 主程序
# ============================================
if __name__ == '__main__':
    print("=" * 50)
    print("PostgreSQL 示例")
    print("=" * 50)
    # example_postgres()
    
    print("\n" + "=" * 50)
    print("MySQL 示例")
    print("=" * 50)
    # example_mysql()
    
    print("\n" + "=" * 50)
    print("Oracle 示例")
    print("=" * 50)
    # example_oracle()
    
    print("\n" + "=" * 50)
    print("便捷函数示例")
    print("=" * 50)
    # example_convenience_functions()
    
    print("\n请取消注释相应的示例来运行!")
