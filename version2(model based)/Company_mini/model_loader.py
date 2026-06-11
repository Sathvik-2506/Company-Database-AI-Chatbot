import os
import re

import torch
from sentence_transformers import SentenceTransformer
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
from vanna.chromadb import ChromaDB_VectorStore


class NativeQuantizedVanna(ChromaDB_VectorStore):

    def __init__(self, config=None):
        # Keep training and Streamlit pointed at the same ChromaDB folder.
        base_dir = os.path.dirname(os.path.abspath(__file__))
        db_path = os.path.join(base_dir, "chromadb")

        print("=" * 80)
        print("CHROMA PATH =", db_path)
        print("=" * 80)

        ChromaDB_VectorStore.__init__(
            self,
            config={
                "path": db_path
            }
        )

        model_id = "Qwen/Qwen2.5-Coder-0.5B-Instruct"
        torch_dtype = torch.float16 if torch.cuda.is_available() else torch.float32

        print(f"Loading {model_id}...")

        self.tokenizer = AutoTokenizer.from_pretrained(model_id)

        self.model = AutoModelForCausalLM.from_pretrained(
            model_id,
            torch_dtype=torch_dtype
        )

        self.pipe = pipeline(
            "text-generation",
            model=self.model,
            tokenizer=self.tokenizer
        )

        print("Loading embedding model...")

        self.embedder = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

        print("Models loaded successfully")

    def submit_prompt(self, prompt, **kwargs):
        """
        Handle prompts coming from Vanna.
        """

        if isinstance(prompt, list):

            system_instruction = {
                "role": "system",
                "content": """
You are an expert MySQL SQL generator.

Rules:
1. Return ONLY SQL.
2. Never explain your answer.
3. Use exact table names from schema.
4. If user asks for employees, prefer employee table.
5. employee_audit contains audit logs.
6. employee_report_count contains aggregated counts.
7. Return exactly one SQL statement.
"""
            }

            messages = [system_instruction] + prompt

        else:

            messages = [
                {
                    "role": "system",
                    "content": """
You are an expert MySQL SQL generator.
Return ONLY SQL.
"""
                },
                {
                    "role": "user",
                    "content": str(prompt)
                }
            ]

        formatted_prompt = self.tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True
        )

        outputs = self.pipe(
            formatted_prompt,
            max_new_tokens=256,
            temperature=0.05,
            do_sample=False,
            return_full_text=False
        )

        generated_sql = self._clean_sql_output(
            outputs[0]["generated_text"].strip()
        )

        print("\n" + "=" * 80)
        print("GENERATED SQL")
        print("=" * 80)
        print(generated_sql)
        print("=" * 80 + "\n")

        return generated_sql

    def _clean_sql_output(self, generated_text):
        fenced_sql = re.search(
            r"```(?:sql)?\s*(.*?)```",
            generated_text,
            flags=re.IGNORECASE | re.DOTALL
        )

        if fenced_sql:
            generated_text = fenced_sql.group(1)

        generated_text = generated_text.strip()
        generated_text = re.sub(
            r"^(sql|query)\s*:\s*",
            "",
            generated_text,
            flags=re.IGNORECASE
        ).strip()

        if ";" in generated_text:
            generated_text = generated_text.split(";", 1)[0].strip() + ";"

        return generated_text

    def generate_embedding(self, text, **kwargs):
        """
        Generate embeddings for ChromaDB retrieval.
        """
        return self.embedder.encode(text).tolist()

    # Required Vanna abstract methods

    def system_message(self, message: str):
        return {
            "role": "system",
            "content": message
        }

    def user_message(self, message: str):
        return {
            "role": "user",
            "content": message
        }

    def assistant_message(self, message: str):
        return {
            "role": "assistant",
            "content": message
        }
