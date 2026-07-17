import json
import base64
from pathlib import Path
from typing import Dict, List

try:
    from .config import LLM_PROVIDER, OPENAI_API_KEY, OPENAI_MODEL, EMBEDDING_MODEL
except ImportError:
    from config import LLM_PROVIDER, OPENAI_API_KEY, OPENAI_MODEL, EMBEDDING_MODEL


class LLMClient:
    def __init__(self):
        self.provider = LLM_PROVIDER

        if self.provider == "openai":
            if not OPENAI_API_KEY:
                raise ValueError("OPENAI_API_KEY missing. Add it to .env.")
            from openai import OpenAI
            self.client = OpenAI(api_key=OPENAI_API_KEY)
        else:
            self.client = None

    def complete_json(self, system_prompt: str, user_prompt: str) -> Dict:
        if self.provider == "mock":
            return self._mock_response()

        response = self.client.responses.create(
            model=OPENAI_MODEL,
            input=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0,
        )

        return self._safe_json(response.output_text)

    def complete_json_with_images(
        self,
        system_prompt: str,
        text_prompt: str,
        image_paths: List[str],
    ) -> Dict:
        if self.provider == "mock":
            return self._mock_response()

        content = [{"type": "input_text", "text": text_prompt}]

        for image_path in image_paths:
            path = Path(image_path)
            if not path.exists():
                continue

            encoded = base64.b64encode(path.read_bytes()).decode("utf-8")
            content.append({
                "type": "input_image",
                "image_url": f"data:image/png;base64,{encoded}",
            })

        response = self.client.responses.create(
            model=OPENAI_MODEL,
            input=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": content},
            ],
            temperature=0,
        )

        return self._safe_json(response.output_text)

    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        if self.provider == "mock":
            import numpy as np
            vectors = []
            for text in texts:
                seed = abs(hash(text)) % (2**32)
                rng = np.random.default_rng(seed)
                vectors.append(rng.normal(size=128).tolist())
            return vectors

        response = self.client.embeddings.create(
            model=EMBEDDING_MODEL,
            input=texts,
        )
        return [item.embedding for item in response.data]

    def _safe_json(self, text: str) -> Dict:
        try:
            return json.loads(text)
        except Exception:
            start = text.find("{")
            end = text.rfind("}")
            if start != -1 and end != -1:
                return json.loads(text[start:end + 1])
            raise ValueError(f"Could not parse JSON:\n{text}")

    def _mock_response(self) -> Dict:
        return {
            "markdown": "Mock extraction: API not enabled.",
            "entities": [],
            "triples": [],
            "equations": [],
            "notes": "LLM_PROVIDER=mock, so no real LLM extraction was performed.",
        }
