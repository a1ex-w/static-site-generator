class HTMLNode():
    def __init__(self, tag:str = None, value:str = None, children:list = None, props:dict = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    # Child classes will override this method to render themselves as html
    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        if self.props is None:
            return "" 

        response = ""
        for prop in self.props:
            a = self.props[prop]
            response += f' {prop}="{a}"'
        return response

    def __repr__(self):
        return f"HTMLNode(tag={self.tag}, value={self.value}, children={self.children}, props={self.props})"

if __name__ == "__main__":
    HTMLNode.props_to_html()