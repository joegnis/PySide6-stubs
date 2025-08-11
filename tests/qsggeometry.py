from typing import cast
from PySide6.QtQuick import (
    QQuickItem,
    QSGNode,
    QSGGeometry,
    QSGGeometryNode
)


class TestItem(QQuickItem):
    """
    A minimum example adapted from the official example "Scene Graph - Custom Geometry"

    URL:
    https://doc.qt.io/qtforpython-6/examples/example_quick_scenegraph_scenegraph_customgeometry.html
    """
    def updatePaintNode(
        self, oldNode: QSGNode, updatePaintNodeData: QQuickItem.UpdatePaintNodeData
    ) -> QSGNode:
        self._node = cast(QSGGeometryNode, oldNode)
        if not self._node:
            self._default_attributes = QSGGeometry.defaultAttributes_Point2D()
            self._geometry = QSGGeometry(self._default_attributes, 10)
        else:
            self._geometry = self._node.geometry()

        vertices2D = self._geometry.vertexDataAsPoint2D()
        vertices2D[0].set(1, 1)
        verticesColored2D = self._geometry.vertexDataAsColoredPoint2D()
        verticesColored2D[0].set(1, 1, 10, 10, 10, 255)
        verticesTexture = self._geometry.vertexDataAsTexturedPoint2D()
        verticesTexture[0].set(1, 1, 1, 1)

        return self._node

# Does not run for now as it needs to create UI
