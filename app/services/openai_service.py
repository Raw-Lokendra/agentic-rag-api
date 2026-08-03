from openai import OpenAI, OpenAIError
from app.core.settings import settings
from app.prompts.tutor import SYSTEM_PROMPT
class OpenAIService:
    def __init__(self):
        self.client = OpenAI(
            api_key = settings.openai_api_key,
            base_url = settings.openai_base_url
            )
        self.model=settings.openai_model


    def ask(self, prompt:str) -> str :
        if settings.use_mock_openai:
            return {
               "answer" :f"Mock AI response  for : {prompt}",
               "usage" : None
            }
        try:
            response = self.client.chat.completions.create(
                model=settings.openai_model,
                messages=[
                    {
                     "role":"system",
                     "content":SYSTEM_PROMPT
                    },
                    {
                    "role":"user",
                    "content":prompt
                 }
                ],
                temperature=0
            )
        except OpenAIError as ex:
            raise RuntimeError(f"Error occured while calling OpenAI : {ex}")
        
        print(f"openai response object is {response}")
        print(f'"prompt_tokens ": {response.usage.prompt_tokens}')
        print(f'"completion_tokens ": {response.usage.completion_tokens}')
        print(f'"total_tokens ": {response.usage.total_tokens}')

        return {
            "answer":response.choices[0].message.content,
            "usage":{
               "prompt_tokens":response.usage.prompt_tokens,
               "completion_tokens":response.usage.completion_tokens,
               "total_tokens":response.usage.total_tokens
            }
        }
             
