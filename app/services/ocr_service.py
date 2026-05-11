import base64
import json
import logging
import os
from typing import Dict
from openai import OpenAI
from app.services.story_category_service import StoreCategoryService


class OCRService:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def extract_ticket_data(self, image_path: str) -> Dict:
        with open(image_path, "rb") as f:
            image_data = base64.b64encode(f.read()).decode("utf-8")

        ext = os.path.splitext(image_path)[1].lower().replace(".", "")
        mime = "jpeg" if ext in ("jpg", "jpeg") else ext

        store_categories = StoreCategoryService.get_all_store_categories()
        categories_hint = ", ".join(
            f"{c.store_name}={c.category}" for c in store_categories
        )

        prompt = (
            "Analiza este ticket/recibo y extrae los datos en JSON con exactamente estas claves:\n"
            "- payment_concept: nombre del establecimiento o comercio\n"
            "- category: categoría del gasto. "
            f"Usa esta lista si el comercio coincide: {categories_hint}. "
            "Si no coincide, infiere la categoría en español.\n"
            "- total: monto total como número decimal sin símbolos\n"
            "- subtotal: subtotal como número decimal sin símbolos, null si no aparece\n"
            "- payment_date: fecha en formato YYYY-MM-DD, null si no aparece\n\n"
            "Responde SOLO con el JSON, sin texto adicional."
        )

        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/{mime};base64,{image_data}",
                                "detail": "low",
                            },
                        },
                    ],
                }
            ],
            max_tokens=300,
            response_format={"type": "json_object"},
        )

        result = json.loads(response.choices[0].message.content)
        logging.info(f"GPT ticket data: {result}")
        return result

    def validate_image(self, image_path: str) -> bool:
        if not os.path.exists(image_path):
            return False
        valid_extensions = [".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".webp"]
        return os.path.splitext(image_path)[1].lower() in valid_extensions


ocr_service = OCRService()
