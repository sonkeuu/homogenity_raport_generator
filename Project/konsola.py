class Konsola:
    def __init__(self, widget):
        self.widget = widget

    def write(self, tekst):
        self.widget.insertPlainText(tekst)
        self.widget.ensureCursorVisible()


    def flush(self):
        pass
