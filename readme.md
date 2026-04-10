# 🚀 Qwen3 0.6B Tool Calling Model (Fine-Tuned)

This project showcases a **fine-tuned Qwen3-0.6B model** capable of performing **tool/function calling tasks** using structured command outputs.

Instead of generating plain text, the model produces **actionable commands** that can be directly executed by external systems or agents.

---

## ✨ Key Highlights

* 🔧 Fine-tuned for **tool calling / function calling** with **17 different tools**
* 🧠 Converts natural language → structured command strings
* ⚡ Lightweight model (**Qwen3-0.6B**) → efficient & fast inference
* 📦 Custom synthetic dataset with **2,000 samples**
* 🎯 Trained with **LoRA** (Low-Rank Adaptation) for parameter-efficient fine-tuning
* 🖥️ Trained on **Kaggle GPU (Tesla T4)** for ~30 minutes
* 📦 GGUF conversion notebook included for mobile/edge deployment

---

## 🎯 Example Outputs

| User Input                                                        | Model Output                                    |
| ----------------------------------------------------------------- | ----------------------------------------------- |
| What time is it?                                                  | `GET_TIME`                                      |
| Set alarm for 8:30 workout                                        | `SET_ALARM: 08:30 \| workout`                   |
| Open chrome                                                       | `OPEN_APP: chrome`                              |
| Weather in Mumbai                                                 | `GET_WEATHER: mumbai`                           |
| write email to ananya@hotmail.com about lunch invitation            | `SEND_EMAIL:  ananya@hotmail.com \| lunch invitation` |
| Set timer for 10 minutes                                          | `SET_TIMER: 10 minutes`                         |
| Hello                                                           | `NO_TOOL`                                       |

---


## 🧠 Model Details

* **Base Model:** Qwen/Qwen3-0.6B
* **Fine-tuning Type:** LoRA (Low-Rank Adaptation)
* **LoRA Configuration:**
  - Rank (`r`): 4
  - Alpha (`lora_alpha`): 16
  - Dropout: 0.1
  - Target Modules: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`
* **Training Precision:** bfloat16
* **Inference Precision:** float16
* **Output Format:** Structured command strings (e.g., `TOOL_NAME: arg1 | arg2`)
* **Training Strategy:** Supervised fine-tuning (SFT) with chat template

---

## 📂 Project Structure

```
.
├── data/
│   ├── tool_dataset_generation.py      # Synthetic dataset generator
│   └── tool_dataset_full.jsonl         # 2,000 training samples
├── training/
│   └── fine_tune_train.ipynb           # LoRA training on Kaggle (Tesla T4)
├── inference/
│   ├── fine_tune_inference.ipynb       # Inference examples with trained model
│   └── convert_to_gguf.ipynb           # Convert model to GGUF format
└── README.md
```

---

## 🏗️ Dataset Generation

The dataset is synthetically generated using `data/tool_dataset_generation.py`.

### Supported Tools (17 Total)

| Category | Tools |
|----------|-------|
| **App Control** | `OPEN_APP`, `CLOSE_APP` |
| **Internet** | `SEARCH_INTERNET`, `GET_WEATHER`, `GET_NEWS` |
| **File Operations** | `CREATE_FILE`, `READ_FILE`, `DELETE_FILE` |
| **Time Management** | `SET_ALARM`, `SET_TIMER`, `GET_TIME` |
| **Communication** | `SEND_SMS`, `SEND_EMAIL` |
| **Text Processing** | `SUMMARIZE_TEXT`, `TRANSLATE_TEXT` |
| **Location** | `GET_LOCATION`, `GET_DIRECTIONS` |
| **Fallback** | `NO_TOOL` (for non-tool conversational inputs) |

### Dataset Features

* **2,000 samples** with 25% NO_TOOL cases for better control
* Multiple prompt variations per tool (4-5 templates each)
* Randomized values from curated lists:
  - 9 apps (chrome, youtube, whatsapp, etc.)
  - 18 contacts (mom, john, ramesh, priya, etc.)
  - 6 email addresses
  - 8 email subjects
  - 5 cities, 10 alarm labels, 7 file contents
* Optional parameters (e.g., alarm labels, email subjects, file content)
* Intelligent formatting based on tool type

### Example Data

```jsonl
{"input": "open chrome", "output": "OPEN_APP: chrome"}
{"input": "set alarm for 08:30 labeled gym time", "output": "SET_ALARM: 08:30 | gym time"}
{"input": "create file abc.txt with content Personal thoughts and ideas", "output": "CREATE_FILE: abc.txt | Personal thoughts and ideas"}
{"input": "write email to ananya@hotmail.com about lunch invitation", "output": "SEND_EMAIL: ananya@hotmail.com | lunch invitation"}
{"input": "hello", "output": "NO_TOOL"}
```

**Dataset Location:** Available on Hugging Face: `Sambit080/tool_dataset_full`

---

## 🏋️ Training

### Environment

* **Platform:** Kaggle Notebook
* **GPU:** NVIDIA Tesla T4
* **Python Version:** 3.12.12
* **Training Time:** ~30 minutes (5 epochs)

### Training Configuration

```python
# Training Arguments
per_device_train_batch_size: 8
gradient_accumulation_steps: 8
num_train_epochs: 5
learning_rate: 2e-4
effective_batch_size: 64 (8 × 8)
max_sequence_length: 128
train/eval split: 90/10
```

### Data Preprocessing

* Chat template with system prompt: "You are a helpful assistant."
* Tokenization with truncation and padding (max_length=128)
* Labels set to input_ids for causal language modeling

### Run Training

Open and run `training/fine_tune_train.ipynb` on Kaggle or local GPU environment.

**Key Dependencies:**
```bash
pip install -U transformers accelerate peft datasets torch
```

---

## ⚡ Inference

### Quick Inference

Open `inference/fine_tune_inference.ipynb` and load the trained LoRA adapters.

```python
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel

base_model_id = "Qwen/Qwen3-0.6B"
lora_path = "/qwen3-tool"

tokenizer = AutoTokenizer.from_pretrained(base_model_id, trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(base_model_id, dtype=torch.float16, device_map="auto")
model = PeftModel.from_pretrained(model, lora_path)
```

### Example Inference Results

```
Input: Set alarm at 7:45 AM
Output: SET_ALARM: 07:45

Input: what is in abc.md
Output: READ_FILE: abc.md

Input: close whatsapp
Output: CLOSE_APP: whatsapp

Input: send email to roy@shovan@dix.com for proposal of partnership
Output: SEND_EMAIL: roy@shovan@dix.com | proposal of partnership

Input: set alarm of 60minute
Output: SET_TIMER: 60 minutes

Input: what is current time
Output: GET_TIME
```

---

## 🔧 How It Works

1. **User Input:** Natural language command (e.g., "open chrome")
2. **Chat Template:** Formatted with system and user roles
3. **Model Inference:** Qwen3-0.6B + LoRA predicts structured tool command
4. **Output Parsing:** Backend parses tool name and parameters
5. **Tool Execution:** Corresponding function/action is triggered

---

## 📸 Demo


<div align="center">
  <img src="demo/demo_1.jpeg" alt="Demo 1 - Tool Calling Example 1" width="48%" style="margin: 1%;" />
  <img src="demo/demo_2.jpeg" alt="Demo 2 - Tool Calling Example 2" width="48%" style="margin: 1%;" />
</div>

<p align="center">
  <em>Real inference outputs from the fine-tuned Qwen3-0.6B model demonstrating structured tool calling capabilities</em>
</p>


---

## 🔮 Future Improvements

* 🔁 Add multi-step tool chaining and sequential execution
* 🧠 RLHF / preference tuning for better tool selection accuracy
* 📱 Deploy on mobile/edge devices using GGUF + llama.cpp
* 🌐 Add more tools (calendar, reminders, automation, APIs)
* ✅ Implement parameter validation and error handling
* 📊 Add evaluation metrics (accuracy, F1 score per tool)
* 🔄 Support for tool response handling and follow-up actions



---

## 📌 Links

* 🤗 Hugging Face Model: [Sambit080/tool-calling-model](https://huggingface.co/Sambit080/tool-calling-model)
* 🤗 Hugging Face Dataset: [Sambit080/tool_dataset_full](https://huggingface.co/datasets/Sambit080/tool_dataset_full)
* 💻 GitHub Repo: *(this repo)*

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!

---

## 👨‍💻 Author

**Sambit Bhattacharyya**

---


### Tags

`tool-calling` `function-calling` `qwen3` `qwen` `llm` `agent` `lora` `peft` `fine-tuning` `structured-output`
