import hashlib
import reportlab.pdfbase.pdfdoc


def apply_reportlab_patch():
    """Patch ReportLab's MD5 calls to prevent Python 3.8 OpenSSL crashes."""
    if hasattr(reportlab.pdfbase.pdfdoc, "md5"):
        orig_pdfdoc_md5 = reportlab.pdfbase.pdfdoc.md5

        def secure_patched_md5(*args, **kwargs):
            # Drop the argument causing Python 3.8 OpenSSL C-level binding crash
            kwargs.pop("usedforsecurity", None)
            return orig_pdfdoc_md5(*args, **kwargs)

        reportlab.pdfbase.pdfdoc.md5 = secure_patched_md5
