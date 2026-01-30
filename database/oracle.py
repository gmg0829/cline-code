"""Oracle数据库操作模块"""

try:
    import cx_Oracle
except ImportError:
    print("请安装 cx_Oracle: pip install cx_Oracle")

from base import BaseDB


class OracleDB(BaseDB):
    """Oracle数据库操作类"""
    
    def __init__(self, host='localhost', port=1521, service_name='orcl',
                 user='system', password=''):
        """初始化Oracle连接参数
        
        Args:
            host: 数据库主机地址
            port: 端口号，默认1521
            service_name: 服务名，默认orcl
            user: 用户名
            password: 密码
        """
        self.host = host
        self.port = port
        self.service_name = service_name
        self.user = user
        self.password = password
        self.dsn = None
        self.conn = None
        self.cursor = None
    
    def connect(self):
        """建立Oracle数据库连接"""
        try:
            # 构建Oracle连接字符串
            self.dsn = cx_Oracle.makedsn(self.host, self.port, service_name=self.service_name)
            
            self.conn = cx_Oracle.connect(
                user=self.user,
                password=self.password,
                dsn=self.dsn
            )
            self.cursor = self.conn.cursor()
            print(f"成功连接到 Oracle: {self.service_name}")
        except Exception as e:
            print(f"连接Oracle失败: {e}")
            raise
    
    def close(self):
        """关闭数据库连接"""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
        print("Oracle连接已关闭")
    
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
        
        col_placeholders = ', '.join([':%s' % (i+1) for i in range(len(columns))])
        col_names = ', '.join(columns)
        
        sql_query = f"INSERT INTO {table} ({col_names}) VALUES ({col_placeholders}) RETURNING id INTO :id"
        
        # Oracle需要使用变量绑定来获取RETURNING值
        id_var = self.cursor.var(cx_Oracle.NUMBER)
        params = values + [id_var]
        
        self.cursor.execute(sql_query, params)
        self.conn.commit()
        
        return int(id_var.getvalue()[0])
    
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
            # Oracle 12c+ 支持 LIMIT 语法，老版本使用 ROWNUM
            sql_query += f" FETCH FIRST {limit} ROWS ONLY"
        
        sql_query += ";"
        
        self.cursor.execute(sql_query)
        results = self.cursor.fetchall()
        
        # 获取列名
        col_names = [col[0] for col in self.cursor.description]
        
        # 转换为字典列表
        return [dict(zip(col_names, row)) for row in results]
    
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
        
        set_clauses = ', '.join([f"{key} = :{key}" for key in data.keys()])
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
            params: 参数元组或字典
            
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
        sql_upper = sql.strip().upper()
        if sql_upper.startswith('SELECT') or sql_upper.startswith('WITH'):
            results = self.cursor.fetchall()
            # 获取列名
            col_names = [col[0] for col in self.cursor.description]
            return [dict(zip(col_names, row)) for row in results]
        else:
            return self.cursor.rowcount


# 便捷函数
def connect(**kwargs) -> OracleDB:
    """创建Oracle数据库连接"""
    db = OracleDB(**kwargs)
    db.connect()
    return db
