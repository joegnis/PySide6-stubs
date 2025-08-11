from PySide6.QtQuick import QQuickItem
from PySide6.QtQml import qmlRegisterType


class TestType(QQuickItem):
    pass


qmlRegisterType(TestType, "QMLFunctions", 1, 0, TestType.__name__)
