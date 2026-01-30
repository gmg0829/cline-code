"""数据库操作基类"""

class BaseDB:
    """数据库操作基类，定义统一的CRUD接口"""
    
    def connect(self, **kwargs):
        """建立数据库连接"""
        raise NotImplementedError
    
    def close(self):
        """关闭数据库连接"""
        raise NotImplementedError
    
    def create(self, table, data):
        """插入数据
        
        Args:
            table: 表名
            data: 字典，键为列名，值为要插入的数据
            
        Returns:
            插入的记录ID
        """
        raise NotImplementedError
    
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
        raise NotImplementedError
    
    def update(self, table, data, where):
        """更新数据
        
        Args:
            table: 表名
            data: 字典，键为列名，值为要更新的数据
            where: 更新条件
            
        Returns:
            更新的行数
        """
        raise NotImplementedError
    
    def delete(self, table, where):
        """删除数据
        
        Args:
            table: 表名
            where: 删除条件
            
        Returns:
            删除的行数
        """
        raise NotImplementedError
    
    def execute(self, sql, params=None):
        """执行原生SQL
        
        Args:
            sql: SQL语句
            params: 参数元组
            
        Returns:
            查询结果或影响行数
        """
        raise NotImplementedError
