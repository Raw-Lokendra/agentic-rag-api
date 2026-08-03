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


    def stream(self, prompt:str) -> str :
        if settings.use_mock_openai:
            #return {
               #"answer" :f"Mock AI response  for : {prompt}",
              # "usage" : None
            #}
            words = [

                "Hello",

                " this",

                " is",

                " streaming",

                " from",

                " mock",

                " mode."

            ]

            for chunks in words:
                yield chunks
            return
        try:
            stream = self.client.chat.completions.create(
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
                stream=True,
                stream_options={"include_usage": True},   # <-- Missing
                temperature=0
            )
            for chunk in stream:
                if chunk.choices:
                    text = chunk.choices[0].delta.content
                    if text:
                     yield text
            #in case of streaming final chunk usage
                if chunk.usage:
                    print(f'"prompt_tokens ": {chunk.usage.prompt_tokens}')
                    print(f'"completion_tokens ": {chunk.usage.completion_tokens}')
                    print(f'"total_tokens ": {chunk.usage.total_tokens}')
        except OpenAIError as ex:
            raise RuntimeError(f"Error occured while calling OpenAI : {ex}")
        
        #print(f"openai response object is {stream}")
        #print(f'"prompt_tokens ": {stream.usage.prompt_tokens}')
        #print(f'"completion_tokens ": {stream.usage.completion_tokens}')
        #print(f'"total_tokens ": {stream.usage.total_tokens}')

        #return {
            #"answer":stream.choices[0].message.content,
           # "usage":{
              # "prompt_tokens":stream.usage.prompt_tokens,
              # "completion_tokens":stream.usage.completion_tokens,
               #"total_tokens":stream.usage.total_tokens
           # }
            
             
