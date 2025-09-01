# # import torch
# # import gradio as gr
# #
# # # Use a pipeline as a high-level helper
# # from transformers import pipeline
# # model_path = ("../Models/models--sshleifer--distilbart-cnn-12-6/snapshots"
# #               "/a4f8f3ea906ed274767e9906dbaede7531d660ff")
# # text_summary = pipeline("summarization", model=model_path,
# #                 torch_dtype=torch.bfloat16)
# # # text = """Elon Reeve Musk FRS (/ˈiːlɒn/ EE-lon; born June 28, 1971) is an international businessman and entrepreneur known for his leadership of Tesla, SpaceX, X (formerly Twitter), and the Department of Government Efficiency (DOGE). Musk has been the wealthiest person in the world since 2021; as of May 2025, Forbes estimates his net worth to be US$424.7 billion."""
# # # print(text_summary(text));
# #
# # def summary (input):
# #     output = text_summary(input)
# #     return output[0]["summary_text"]
# # gr.close_all()
# # demo = gr.Interface(fn=summary,input="text",output="text")
# #
# # demo.launch()
# #import torch
# import torch
# import gradio as gr
# from transformers import pipeline
#
# model_path = "../Models/models--sshleifer--distilbart-cnn-12-6/snapshots/a4f8f3ea906ed274767e9906dbaede7531d660ff"
#
# # Load summarization pipeline
# text_summary = pipeline("summarization", model=model_path)
#
# def summary(input_text):
#     result = text_summary(input_text)
#     return result[0]["summary_text"]
#
# # Create Gradio interface
# # demo = gr.Interface(fn=summary,inputs="text",outputs="text")
# demo = gr.Interface(fn=summary,
#                     Input = [gr.Textbox(label="Input text to Summarize",lines=6)],
#                     Output = [gr.Textbox(label="Summarized text",lines=4)],
#                     Title = "@genai Project:Text Summarizer",
#                     description = "This application will be used to create to summarize the text")
# demo.launch()
# # demo.launch()
#

import torch
import gradio as gr
from transformers import pipeline
model_path = "../Models/models--sshleifer--distilbart-cnn-12-6/snapshots/a4f8f3ea906ed274767e9906dbaede7531d660ff"

# Load summarization pipeline
text_summary = pipeline("summarization", model=model_path)

def summary(input_text):
    result = text_summary(input_text)
    return result[0]["summary_text"]

# Corrected Gradio interface
demo = gr.Interface(
    fn=summary,
    inputs=[gr.Textbox(label="Input text to Summarize", lines=6)],
    outputs=[gr.Textbox(label="Summarized text", lines=4)],
    title="@genai Project: Text Summarizer",
    description="This application will be used to summarize the text"
)

demo.launch()
