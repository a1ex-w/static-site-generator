from enum import Enum

class TextType(Enum):
    PLAIN_TEXT = "plain"
    BOLD_TEXT = "**Bold text**"
    ITALIC_TEXT = "_Italic text_"
    CODE_TEXT = "`Code text`"
    LINKS_TEXT = "Links, in this format: [anchor text](url)"
    IMAGES_TEXT = "Images, in this format: ![alt text](url)"

class TextNode():
    def __init__(self, text, text_type, url):
        self.text = text
        self.text_type = text_type
        self.url = None
    
    def __eq__(self, other):
        if self == other:
            return True
    
    def __repr__(self):
        return TextNode(self.text,self.text_type, self.url)
        

    