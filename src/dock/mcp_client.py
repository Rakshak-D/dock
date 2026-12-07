import asyncio
from pathlib import Path
import sys
from mcp import Client,StdioServerParameters

server=StdioServerParameters(
    command=sys.executable,
    args=[
        str(Path(__file__).with_name("mcp_server.py"))
    ]
)

async def main():
    async with Client(server) as client:
        result=await client.list_tools()
        
        tools=result.tools
        
        for i,tool in enumerate(tools):
            print(f"{i}--{tool.name}")                 
        
        option=int(input("Select a tool:"))
        selected_tool=tools[option]
        
        print(selected_tool.name)
        print(selected_tool.input_schema)
        
        schema=selected_tool.input_schema
        
        properties= schema.get("properties",{})
        required=schema.get("required",{})
        
        print(properties)
        print(required)    
if __name__ == "__main__":
    asyncio.run(main())            
            