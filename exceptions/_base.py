
## Project BaseException cls, child exception cls can inherit from ReportAutomationBaseException parent cls.

class ReportAutomationBaseException(Exception):
    def __init__(self, details: str = "", code: int = 200, headers: dict | None = None):
        super(ReportAutomationBaseException, self).__init__()

        self.details: str = details
        self.code: int = code
        self.header: dict | None = headers

    def _parse_error(self):
        return "Metadata %s Code %s" % (self.details, self.code)
    
    def __repr__(self):
        return "ReportAutomationBaseException(details=%s, code=%s)" % (self.details, self.code)
    
    def __str__(self):
        return str(self.details)