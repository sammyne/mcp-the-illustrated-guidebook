# 100% Local MCP Client

## 快速开始

### 1. 部署 MCP 服务器
```bash
uv run src/server.py
```

### 2. 运行客户端

交互示意图如下
```bash
Available tools:
add_data: Add new data to the people table using a SQL INSERT query.

    Args:
        query (str): SQL INSERT query following this format:
            INSERT INTO people (name, age, profession)
            VALUES ('John Doe', 30, 'Engineer')
        
    Schema:
        - name: Text field (required)
        - age: Integer field (required)
        - profession: Text field (required)
        Note: 'id' field is auto-generated
    
    Returns:
        bool: True if data was added successfully, False otherwise
    
    Example:
        >>> query = '''
        ... INSERT INTO people (name, age, profession)
        ... VALUES ('Alice Smith', 25, 'Developer')
        ... '''
        >>> add_data(query)
        True
    
read_data: Read data from the people table using a SQL SELECT query.

    Args:
        query (str, optional): SQL SELECT query. Defaults to "SELECT * FROM people".
            Examples:
            - "SELECT * FROM people"
            - "SELECT name, age FROM people WHERE age > 25"
            - "SELECT * FROM people ORDER BY age DESC"
    
    Returns:
        list: List of tuples containing the query results.
              For default query, tuple format is (id, name, age, profession)
    
    Example:
        >>> # Read all records
        >>> read_data()
        [(1, 'John Doe', 30, 'Engineer'), (2, 'Alice Smith', 25, 'Developer')]
        
        >>> # Read with custom query
        >>> read_data("SELECT name, profession FROM people WHERE age < 30")
        [('Alice Smith', 'Developer')]
    

Enter 'exit' to quit

Enter your message: Add to the db: Alice Li whose age is 20 and is a basketball player

User: Add to the db: Alice Li whose age is 20 and is a basketball player
Calling tool add_data with kwargs {'query': "INSERT INTO people (name, age, profession)\nVALUES ('Alice Li', 20, 'basketball player')"}
Tool add_data returned meta=None content=[TextContent(type='text', text='true', annotations=None, meta=None)] structuredContent={'result': True} isError=False
Agent: The data for Alice Li, age 20, and profession as a basketball player has been successfully added to the database.

Enter your message: fetch data

User: fetch data
Calling tool read_data with kwargs {}
Tool read_data returned meta=None content=[TextContent(type='text', text='1', annotations=None, meta=None), TextContent(type='text', text='Alice Li', annotations=None, meta=None), TextContent(type='text', text='20', annotations=None, meta=None), TextContent(type='text', text='basketball player', annotations=None, meta=None)] structuredContent=None isError=False
Agent: Here is the current data in the database:

1. **ID**: 1  
   **Name**: Alice Li  
   **Age**: 20  
   **Profession**: basketball player  

Let me know if you'd like to add more data or perform any other operations!

Enter your message:
```

## 参考文献
- 源码 https://lightning.ai/akshay-ddods/studios/build-a-private-secure-mcp-client-100-local?view=public&section=featured&tab=files&path=cloudspaces%2F01jsy5emk55q24h88hk4hc5p13
