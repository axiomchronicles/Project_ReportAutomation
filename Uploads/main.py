from aquilify.wrappers import Request, Response
from aquilify.responses import JsonResponse

from Automation.exceptions._base import ReportAutomationBaseException
from Automation.utils import parse_minetype, parse_content
from Automation._dbconstructor import uploadscollection

class AutomationUploads:
    REPORT_ID: int = 1
    REQUEST_ID_METANAME: str = "requestId"

    @staticmethod
    async def requestUploadPostMethod(request: Request) -> Response:
        try:
            if not request.method == "POST":
                raise ReportAutomationBaseException(details="Method Not Allowed %s" % (request.method), code=405)
            
            uploadFile = await request.form()
            file = uploadFile["file"]
            metadata = uploadFile["metadata"]

            filename = file.filename
            

        except ReportAutomationBaseException as rx:
            return JsonResponse(content={"error": str(rx.details)}, status=rx.code, headers=rx.header \
                                if rx.header != None else None)
        
        except Exception as exc:
            return JsonResponse(content={"error": str(exc)}, status=500)