"""The fixed words of the books and the pages, in English and in Vietnamese."""

from __future__ import annotations

STATE = {
    "en": {
        "draft": "This text is a first version. Nobody has compared it with the source.",
        "checked": "This text was checked by program and by a second reading. No person has read it yet.",
        "signed": "A person compared a part of this text with the source.",
        "read": "A person who knows the subject and the language read all of this text.",
    },
    "vi": {
        "draft": "Đây là bản đầu tiên. Chưa ai đối chiếu bản này với nguyên bản.",
        "checked": "Bản này đã được kiểm tra bằng chương trình và qua lần đọc thứ hai. Chưa có người nào đọc bản này.",
        "signed": "Đã có người đối chiếu một phần bản này với nguyên bản.",
        "read": "Một người hiểu cả chuyên môn lẫn ngôn ngữ đã đọc toàn bộ bản này.",
    },
}

WORDS = {
    "en": {
        "library": "Math 3.0 Classics",
        "version": "Version",
        "notes": "Notes of this edition",
        "authors_notes": "Notes",
        "about": "About this text",
        "original": "Original text",
        "translation": "English translation",
        "source": "Source",
        "online": "The source on the web",
        "steps": "The steps",
        "misprints": "Errors in the source",
        "misprints_intro": "The text keeps these errors.",
        "printed": "In the source",
        "correct": "Correct",
        "licence": "Licence",
        "made_by": "made by",
        "report": "Did you find an error? Please tell us:",
        "page": "Page",
        "marks": "A small number shows where a page of the source starts.",
        "outside": "Our notes are at the end of a section, outside the old text.",
    },
    "vi": {
        "library": "Tủ sách Toán học kinh điển",
        "version": "Phiên bản",
        "notes": "Chú thích của bản này",
        "authors_notes": "Chú thích",
        "about": "Về bản này",
        "original": "Nguyên bản",
        "translation": "Bản dịch tiếng Việt",
        "source": "Nguồn",
        "online": "Nguồn trên mạng",
        "steps": "Các bước",
        "misprints": "Lỗi trong nguồn",
        "misprints_intro": "Văn bản giữ nguyên các lỗi này.",
        "printed": "Trong nguồn",
        "correct": "Đúng ra là",
        "licence": "Giấy phép",
        "made_by": "do",
        "report": "Bạn thấy lỗi? Xin cho chúng tôi biết:",
        "page": "Trang",
        "marks": "Con số nhỏ cho biết một trang của nguồn bắt đầu ở đâu.",
        "outside": "Chú thích của chúng tôi nằm ở cuối mỗi phần và không thuộc văn bản cổ.",
    },
}

STEP = {
    "en": {
        "transcribe": "Copy of the text from the scan",
        "import": "Copy of the text from a free edition",
        "translate": "Translation from the original",
        "note": "Our notes",
        "compare": "Second reading against the source",
        "correct": "Corrections",
        "score": "Test with planted errors",
        "sign": "Check of a part by a person",
        "read": "Reading of the whole text by a person",
    },
    "vi": {
        "transcribe": "Chép văn bản từ bản quét",
        "import": "Lấy văn bản từ một ấn bản tự do",
        "translate": "Dịch từ nguyên bản",
        "note": "Viết chú thích",
        "compare": "Đọc lần thứ hai, đối chiếu với nguồn",
        "correct": "Sửa lỗi",
        "score": "Kiểm tra bằng lỗi cài sẵn",
        "sign": "Người đối chiếu một phần",
        "read": "Người đọc toàn bộ văn bản",
    },
}

LANGUAGE = {
    "en": {
        "deu": "German",
        "lat": "Latin",
        "grc": "Ancient Greek",
        "fra": "French",
        "ita": "Italian",
        "vec": "Venetian",
        "ara": "Arabic",
        "san": "Sanskrit",
        "lzh": "Classical Chinese",
        "zho": "Chinese",
        "vie": "Vietnamese",
        "akk": "Akkadian",
        "sux": "Sumerian",
        "eng": "English",
    },
    "vi": {
        "deu": "tiếng Đức",
        "lat": "tiếng Latinh",
        "grc": "tiếng Hy Lạp cổ",
        "fra": "tiếng Pháp",
        "ita": "tiếng Ý",
        "vec": "tiếng Venezia",
        "ara": "tiếng Ả Rập",
        "san": "tiếng Phạn",
        "lzh": "chữ Hán",
        "zho": "tiếng Trung",
        "vie": "tiếng Việt",
        "akk": "tiếng Akkad",
        "sux": "tiếng Sumer",
        "eng": "tiếng Anh",
    },
}

# The two-letter codes that web pages and EPUB files use.
SHORT = {"deu": "de", "lat": "la", "fra": "fr", "ita": "it", "ara": "ar", "san": "sa", "zho": "zh", "vie": "vi", "eng": "en"}
