class HTMLNode():
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError
    
    def props_to_html(self):
        return ("".join([f' {prop}="{value}"' for (prop, value) in self.props.items()]) if self.props else "")
    
    def __repr__(self):
        return f"HTMLNode(tag=<{self.tag}>, value={self.value}, children={len(self.children) if self.children else 0}, props={list(self.props.keys()) if self.props else None})"