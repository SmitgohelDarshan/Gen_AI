from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

# Change the local llm path to download
# import os
# os.environ['HF_HOME'] = 'D:/huggingface_cache'

llm = HuggingFacePipeline.from_model_id(
    model_id='Qwen/Qwen2.5-1.5B-Instruct',
    task='text-generation',
    pipeline_kwargs=dict(temperature=0.5, max_new_tokens=100)
)

model = ChatHuggingFace(llm=llm)

result = model.invoke("What is the name of the Writer of Harry Potter Book")

print(result.content)