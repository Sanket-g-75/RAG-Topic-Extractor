import yaml
from langchain_core.prompts import PromptTemplate


with open("config.yaml", "r") as f:
    config = yaml.safe_load(f)

keywords_extractor_template = config['prompts']['keywords_extractor_template']



keywords_extractor_prompt = PromptTemplate(
    template = keywords_extractor_template,
    input_variables=['text']
)
