# Python Database Operations

Python 数据库操作模块，支持 PostgreSQL、MySQL、Oracle 的基础 CRUD 操作。

## 安装依赖

```bash
# PostgreSQL
pip install psycopg2-binary

# MySQL
pip install pymysql

# Oracle
pip install cx_Oracle
```

## 使用方法

### PostgreSQL

```python
from database.postgres import PostgresDB

db = PostgresDB(
    host='localhost',
    port=5432,
    database='test_db',
    user='postgres',
    password='your_password'
)
db.connect()

# 创建
db.create('users', {'name': '张三', 'age': 25})

# 读取
users = db.read('users', where='age > 18')

# 更新
db.update('users', {'age': 26}, 'name = %s', ('张三',))

# 删除
db.delete('users', 'age > 100')

db.close()
```

### MySQL

```python
from database.mysql import MySQLDB

db = MySQLDB(
    host='localhost',
    port=3306,
    database='test_db',
    user='root',
    password='your_password'
)
db.connect()
# ... CRUD 操作同上
db.close()
```

### Oracle

```python
from database.oracle import OracleDB

db = OracleDB(
    host='localhost',
    port=1521,
    service_name='orcl',
    user='system',
    password='your_password'
)
db.connect()
# ... CRUD 操作同上
db.close()
```

## API 文档

### 通用方法

| 方法 | 说明 |
|------|------|
| `create(table, data)` | 插入数据 |
| `read(table, columns, where, order_by, limit)` | 查询数据 |
| `update(table, data, where)` | 更新数据 |
| `delete(table, where)` | 删除数据 |
| `execute(sql, params)` | 执行原生 SQL |

## 项目结构

```
cursor-code/
├── database/
│   ├── base.py      # 基础抽象类
│   ├── postgres.py  # PostgreSQL 实现
│   ├── mysql.py     # MySQL 实现
│   ├── oracle.py    # Oracle 实现
│   └── example.py   # 使用示例
├── .gitignore
└── README.md
```

## License

MIT
