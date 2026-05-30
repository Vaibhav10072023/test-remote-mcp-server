from fastmcp import FastMCP
import random ,json

mcp=FastMCP("Simple Calculator Server")

@mcp.tool
def add(a:float,b:float)->float:
    """add two numbers together"""

    return a+b

@mcp.tool
def random_number(min_val:int=1,max_val:int=100)->int:
    """generate a random number within a range"""

    return random.randint(min_val,max_val)

@mcp.resource("info://server")
def server_info()->str:
    """get information about this server"""

    info={
        'name':'simple calculator server',
        'version':'1.0.0',
        'description':'a basic MCP server with main tools',
        'tools':['add','random_number'],
        'author':'Vaibhav Negi'
    }

    return json.dump(info,indent=2)


if __name__ == "__main__":
    mcp.run(transport='http',host='0.0.0.0',port=8000)
