import json
import random

# -------------------------
# TOOL VALUES
# -------------------------
DATA = {
    "apps": ["chrome", "youtube", "notepad", "calculator", "whatsapp", "cmd", "word", "excel", "linkedin"],
    "cities": ["delhi", "kolkata", "mumbai", "london", "new york"],
    "files": ["notes.txt", "data.csv", "report.docx", "readme.md", "abc.txt"],
    "contacts": ["mom", "dad", "john", "alice", "Mark Adams", "Amanda Baker", "ramesh", "binay das", "rounak",
                 "tiyasa roy", "amit", "sneha", "rahul", "priya", "arjun", "neha", "sourav", "ananya"],
    "emails": ["test@gmail.com", "user@yahoo.com","priya@gmail.com","sonusood@gmail.com","sourav@yahoo.com","ananya@hotmail.com"],
    "email_subjects": ["apply for leave", "meeting tomorrow", "project update", "lunch invitation", "feedback request", "birthday party", "work from home", "resignation letter"],
    "topics": ["AI news", "python tutorial", "stock market","world cup news","sports news"],
    "languages": ["hindi", "french", "spanish","bengali","english"],
    "places": ["restaurant", "hospital", "mall","school","university"],
    "times": ["07:00", "08:30", "18:45", "22:00","05:20"],
    "durations": ["5 minutes", "10 minutes", "1 hour"],
    "alarm_labels": ["wake up", "morning meeting", "gym time", "medication", "lunch break", "study time", "workout", "daily standup"],
    "file_contents": ["This is a test file.", "Meeting notes from today", "Hello World program", "Data export from database", "Personal thoughts and ideas", "TODO list for this week", "Important passwords", "Project requirements document"],
    "texts": ["This is a long article about AI.", "Explain quantum physics simply."]
}

# -------------------------
# PROMPT TEMPLATES
# -------------------------
TEMPLATES = {
    "OPEN_APP": [
        "open {}", "launch {}", "start {} app", "please open {}", "can you open {}"
    ],
    "CLOSE_APP": [
        "close {}", "exit {}", "terminate {}", "stop {} app"
    ],
    "SEARCH_INTERNET": [
        "search for {}", "google {}", "look up {}", "find {} online"
    ],
    "GET_WEATHER": [
        "weather in {}", "temperature in {}", "how's weather in {}"
    ],
    "GET_NEWS": [
        "latest news about {}", "news on {}", "what's happening in {}"
    ],
    "CREATE_FILE": [
        "create file {}", "make a file named {}", "new file {}", "create file {} with content {}", "make a file named {} containing {}"
    ],
    "READ_FILE": [
        "read {}", "open file {}", "show contents of {}"
    ],
    "DELETE_FILE": [
        "delete {}", "remove file {}", "erase {}"
    ],
    "SET_ALARM": [
        "set alarm for {}", "wake me at {}", "alarm at {}", "set alarm for {} labeled {}", "set alarm for {} with label {}"
    ],
    "SET_TIMER": [
        "set timer for {}", "start timer {}", "countdown {}"
    ],
    "GET_TIME": [
        "what time is it", "current time", "tell me time"
    ],
    "SEND_SMS": [
        "send sms to {}", "text {}", "message {}"
    ],
    "SEND_EMAIL": [
        "email {}", "send mail to {}", "write email to {} about {}", "write email to {}"
    ],
    "SUMMARIZE_TEXT": [
        "summarize this {}", "shorten {}", "give summary of {}"
    ],
    "TRANSLATE_TEXT": [
        "translate to {}", "convert text to {}", "translate into {}"
    ],
    "GET_LOCATION": [
        "where am i", "my location", "current location"
    ],
    "GET_DIRECTIONS": [
        "directions to {}", "how to go to {}", "navigate to {}"
    ]
}


# -------------------------
# OUTPUT FORMATTER
# -------------------------
def format_output(tool, value=None, extra=None):
    if tool == "SET_ALARM":
        if extra:
            return f"{tool}: {value} | {extra}"
        else:
            return f"{tool}: {value}"
    elif tool == "SET_TIMER":
        return f"{tool}: {value}"
    elif tool == "SEND_SMS":
        return f"{tool}: {value} "
    elif tool == "SEND_EMAIL":
        if extra:
            return f"{tool}: {value} | {extra}"
        else:
            return f"{tool}: {value}"
    elif tool == "CREATE_FILE":
        if extra:
            return f"{tool}: {value} | {extra}"
        else:
            return f"{tool}: {value}"
    elif tool == "SUMMARIZE_TEXT":
        return f"{tool}: {value}"
    elif tool == "TRANSLATE_TEXT":
        return f"{tool}: {value}"
    elif value:
        return f"{tool}: {value}"
    else:
        return f"{tool}"


# -------------------------
# VALUE PICKER
# -------------------------
def get_value(tool):
    if tool in ["OPEN_APP", "CLOSE_APP"]:
        return random.choice(DATA["apps"])
    elif tool == "SEARCH_INTERNET":
        return random.choice(DATA["topics"])
    elif tool in ["GET_WEATHER"]:
        return random.choice(DATA["cities"])
    elif tool == "GET_NEWS":
        return random.choice(DATA["topics"])
    elif tool in ["CREATE_FILE", "READ_FILE", "DELETE_FILE"]:
        return random.choice(DATA["files"])
    elif tool == "SET_ALARM":
        return random.choice(DATA["times"])
    elif tool == "SET_TIMER":
        return random.choice(DATA["durations"])
    elif tool == "SEND_SMS":
        return random.choice(DATA["contacts"])
    elif tool == "SEND_EMAIL":
        return random.choice(DATA["emails"])
    elif tool == "SUMMARIZE_TEXT":
        return random.choice(DATA["texts"])
    elif tool == "TRANSLATE_TEXT":
        return random.choice(DATA["languages"])
    elif tool == "GET_DIRECTIONS":
        return random.choice(DATA["places"])
    else:
        return None


# -------------------------
# GENERATE SAMPLE
# -------------------------
def generate_sample():
    tool = random.choice(list(TEMPLATES.keys()))
    template = random.choice(TEMPLATES[tool])
    value = get_value(tool)

    if tool == "SEND_EMAIL":
        # 70% chance to include a subject, 30% without subject
        if random.random() < 0.7:
            subject = random.choice(DATA["email_subjects"])
            # Check if template has two placeholders (email + subject)
            if template.count("{}") == 2:
                prompt = template.format(value, subject)
                output = format_output(tool, value, subject)
            else:
                prompt = template.format(value) + f" about {subject}"
                output = format_output(tool, value, subject)
        else:
            # No subject case - use template with only email
            # Filter out templates that need 2 arguments
            email_templates_single = [t for t in TEMPLATES["SEND_EMAIL"] if t.count("{}") == 1]
            template = random.choice(email_templates_single)
            prompt = template.format(value)
            output = format_output(tool, value)
    elif tool == "SET_ALARM":
        # 60% chance to include a label, 40% without label
        if random.random() < 0.6:
            label = random.choice(DATA["alarm_labels"])
            # Check if template has two placeholders (time + label)
            if template.count("{}") == 2:
                prompt = template.format(value, label)
                output = format_output(tool, value, label)
            else:
                prompt = template.format(value) + f" labeled {label}"
                output = format_output(tool, value, label)
        else:
            # No label case - use template with only time
            alarm_templates_single = [t for t in TEMPLATES["SET_ALARM"] if t.count("{}") == 1]
            template = random.choice(alarm_templates_single)
            prompt = template.format(value)
            output = format_output(tool, value)
    elif tool == "CREATE_FILE":
        # 65% chance to include content, 35% without content
        if random.random() < 0.65:
            content = random.choice(DATA["file_contents"])
            # Check if template has two placeholders (filename + content)
            if template.count("{}") == 2:
                prompt = template.format(value, content)
                output = format_output(tool, value, content)
            else:
                prompt = template.format(value) + f" with content: {content}"
                output = format_output(tool, value, content)
        else:
            # No content case - use template with only filename
            file_templates_single = [t for t in TEMPLATES["CREATE_FILE"] if t.count("{}") == 1]
            template = random.choice(file_templates_single)
            prompt = template.format(value)
            output = format_output(tool, value)
    elif value:
        prompt = template.format(value)
        output = format_output(tool, value)
    else:
        prompt = template
        output = format_output(tool)

    return {"input": prompt, "output": output}


# -------------------------
# NO TOOL CASES
# -------------------------
NO_TOOL = [
    "hello", "how are you", "tell me a joke",
    "who are you", "write a poem","sing a song"
]


def generate_no_tool():
    return {"input": random.choice(NO_TOOL), "output": "NO_TOOL"}


# -------------------------
# DATASET CREATOR
# -------------------------
def create_dataset(n=2000, file_name="tool_dataset_full.jsonl"):
    data = []

    for _ in range(n):
        if random.random() < 0.25:
            data.append(generate_no_tool())
        else:
            data.append(generate_sample())

    with open(file_name, "w") as f:
        for item in data:
            f.write(json.dumps(item) + "\n")

    print(f"Saved {n} samples to {file_name}")


# -------------------------
# RUN
# -------------------------
create_dataset(2000)
