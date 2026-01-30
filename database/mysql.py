"""MySQL数据库操作模块"""

try:
    import pymysql
    from pymysql.cursors import DictCursor
except ImportError:
    print("请安装 pymysql: pip install pymysql")

from base import BaseDB


class MySQLDB(BaseDB):
    """MySQL数据库操作类"""
    
    def __init__(self, host='localhost', port=3306, database='mysql',
                 user='root', password='', charset='utf8mb4'):
        """初始化MySQL连接参数
        
        Args:
            host: 数据库主机地址
            port: 端口号，默认3306
            database: 数据库名
            user: 用户名
            password: 密码
            charset: 字符集，默认utf8mb4
        """
        self.host = host
        self.port = port
        self.database = database
        self.user = user
        self.password = password
        self.charset = charset
        self.conn = None
        self.cursor = None
    
    def connect(self):
        """建立MySQL数据库连接"""
        try:
            self.conn = pymysql.connect(
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.user,
                password=self.password,
                charset=self.charset,
                cursorclass=DictCursor
            )
            self.cursor = self.conn.cursor()
            print(f"成功连接到 MySQL: {self.database}")
        except Exception as e:
            print(f"连接MySQL失败: {e}")
            raise
    
    def close(self):
        """关闭数据库连接"""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
        print("MySQL连接已关闭")
    
    def create(self, table, data):
        """插入数据
        
        Args:
            table: 表名
            data: 字典，键为列名，值为要插入的数据
            
        Returns:
            插入的记录ID
        """
        if not self.conn:
            self.connect()
        
        columns = list(data.keys())
        values = list(data.values())
        
        col_placeholders = ', '.join(['%s'] * len(columns))
        col_names = ', '.join(columns)
        
        sql_query = f"INSERT INTO {table} ({col_names}) VALUES ({col_placeholders});"
        
        self.cursor.execute(sql_query, values)
        self.conn.commit()
        
        return self.cursor.lastrowid
    
    def read(self, table, columns="*", where=None, order_by=None, limit=None):
        """查询数据
        
        Args:
            table: 表名
            columns: 要查询的列，默认为 *
            where: 查询条件 (可选)
            order_by: 排序字段 (可选)
            limit: 限制返回行数 (可选)
            
        Returns:
            查询结果列表
        """
        if not self.conn:
            self.connect()
        
        sql_query = f"SELECT {columns} FROM {table}"
        
        if where:
            sql_query += f" WHERE {where}"
        
        if order_by:
            sql_query += f" ORDER BY {order_by}"
        
        if limit:
            sql_query += f" LIMIT {limit}"
        
        sql_query += ";"
        
        self.cursor.execute(sql_query)
        results = self.cursor.fetchall()
        
        return results
    
    def update(self, table, data, where):
        """更新数据
        
        Args:
            table: 表名
            data: 字典，键为列名，值为要更新的数据
            where: 更新条件
            
        Returns:
            更新的行数
        """
        if not self.conn:
            self.connect()
        
        set_clauses = ', '.join([f"{key} = %s" for key in data.keys()])
        values = list(data.values())
        
        sql_query = f"UPDATE {table} SET {set_clauses} WHERE {where};"
        
        self.cursor.execute(sql_query, values)
        self.conn.commit()
        
        return self.cursor.rowcount
    
    def delete(self, table, where):
        """删除数据
        
        Args:
            table: 表名
            where: 删除条件
            
        Returns:
            删除的行数
        """
        if not self.conn:
            self.connect()
        
        sql_query = f"DELETE FROM {table} WHERE {where};"
        
        self.cursor.execute(sql_query)
        self.conn.commit()
        
        return self.cursor.rowcount
    
    def execute(self, sql, params=None):
        """执行原生SQL
        
        Args:
            sql: SQL语句
            params: 参数元组
            
        Returns:
            查询结果或影响行数
        """
        if not self.conn:
            self.connect()
        
        if params:
            self.cursor.execute(sql, params)
        else:
            self.cursor.execute(sql)
        
        self.conn.commit()
        
        # 判断是查询还是更新
        if sql.strip().upper().startswith('SELECT'):
            results = self.cursor.fetchall()
            return results
        else:
            return self.cursor.rowcount


# 便捷函数
def connect(**kwargs) -> MySQLDB:
    """创建MySQL数据库连接"""
    db = MySQLDB(**kwargs)
    db.connect()
    return db
