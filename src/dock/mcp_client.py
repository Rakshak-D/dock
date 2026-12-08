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
        if not tools:
            print("No tools available.")
            return
        while True: 
            for i,tool in enumerate(tools):
                print(f"{i}--{tool.name}")                 
            
            if input("Press enter to continue or '/exit' to exit : ") =='/exit':
                return
            try:
                option=int(input("Select a tool:"))
            except ValueError:
                print("Type a valid number.")
                continue
            
            if not 0 <= option <len(tools):
                print("Enter a valid option.")
                continue
                
            selected_tool=tools[option]
            
            
            print(selected_tool.name)
            print(selected_tool.input_schema)
            
            schema=selected_tool.input_schema
            
            properties= schema.get("properties",{})
            required=schema.get("required",[])
            
            print(properties)
            print(required) 
            
            arguments={}        
            
            for name in required:
                argument_type=properties[name]['type']
                
                value=input(f"Enter {name} :")
                
                if argument_type == "integer":
                    try:
                        value=int(value)
                    except ValueError:
                        print("Expected a integer")    
                        break
                arguments[name]=value
            else:
                response=await client.call_tool(
                    selected_tool.name,
                    arguments
                )
                
                if response.is_error:
                    print(response.content)
                else:
                    print(response.structured_content)    
        
           
if __name__ == "__main__":
    asyncio.run(main())            
            