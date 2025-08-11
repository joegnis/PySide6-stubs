from PySide6.QtCore import QObject, Property, Signal


class Test(QObject):
    propChanged = Signal()

    def get_prop(self) -> str:
        return 'prop'

    def set_prop(self, value: str) -> None:
        pass

    prop = Property(str, get_prop, set_prop, notify=propChanged)

t = Test()
