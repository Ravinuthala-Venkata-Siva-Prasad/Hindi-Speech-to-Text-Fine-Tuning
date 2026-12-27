import re


class HindiTextNormalizer:

    def __init__(self):

        self.corrections = {
            "प्रस्तुथी": "प्रस्तुति",
            "प्रस्तुथि": "प्रस्तुति",
            "प्रस्तुथी": "प्रस्तुति",
            "प्रस्तुती": "प्रस्तुति",

            "साकशर्त": "साक्षरता",
            "साकशरता": "साक्षरता",

            "फाउंडेशनलिट्रेसी": "फाउंडेशनल लिटरेसी",
            "फाउंडेशनल लिट्रेसी": "फाउंडेशनल लिटरेसी",

            "न्यूमरेसी": "न्यूमेरेसी",
            "एन न्यूमेरेसी": "एंड न्यूमेरेसी",

            "एफ़ेलेन": "एफएलएन",
            "एफेलेन": "एफएलएन"
        }

    def normalize(self, text):

        if not text:
            return ""

        text = text.strip()

        for wrong, correct in self.corrections.items():
            text = text.replace(wrong, correct)

        text = re.sub(r"\s+", " ", text)

        text = re.sub(r"\s+([।,?!])", r"\1", text)

        text = re.sub(r"([।,?!])([^\s])", r"\1 \2", text)

        return text.strip()