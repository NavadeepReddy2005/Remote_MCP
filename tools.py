from fastmcp import FastMCP

mcp = FastMCP("Tools")

@mcp.tool()
def CompoundIntrest(p,r,n):
    '''It is a tool to calculate compound intrest,it receives three items principle amount (p),rate of intrest (r),number years (n) , it returns compound intrest.'''
    result = p*(1+(r/10))**n-p

    return result

if __name__ == "__main__":
    mcp.run()