class MultiTypeData(bytes):
    def __new__(cls, data: bytes, encoding: str = 'utf-8', show_hex: bool = False):
        obj = super().__new__(cls, data)
        obj.encoding = encoding
        obj.show_hex = show_hex
        return obj

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, MultiTypeData):
            return False
        return (
            super() == super(MultiTypeData, other)
            and self.encoding == other.encoding
            and self.show_hex == other.show_hex
        )
