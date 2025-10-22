# Greeting Application (问候应用)

A simple multilingual greeting application that supports Chinese and English greetings with time-based contextual messages.

## Features (功能)

- **Time-based greetings**: Automatically selects appropriate greetings based on current time
- **Multilingual support**: Supports both Chinese (中文) and English
- **Personalized greetings**: Optional name parameter for personalized messages
- **Smart time detection**: 
  - Morning (5-12): 早上好 / Good morning
  - Afternoon (12-18): 下午好 / Good afternoon  
  - Evening (18-22): 晚上好 / Good evening
  - Other times: 你好 / Hello

## Usage (使用方法)

### Basic Usage

```bash
# Default Chinese greeting
python greet.py

# English greeting
python greet.py en

# Chinese greeting with name
python greet.py zh 张三

# English greeting with name
python greet.py en John
```

### Examples (示例)

```bash
$ python greet.py
早上好！
欢迎使用问候程序！

$ python greet.py en Alice
Good morning, Alice!
Welcome to the greeting program, Alice!

$ python greet.py zh 李华
下午好，李华！
欢迎使用问候程序，李华！
```

## Requirements (要求)

- Python 3.6 or higher
- No external dependencies (uses standard library only)

## Installation (安装)

1. Clone the repository
2. Run the greeting application:
   ```bash
   python greet.py
   ```

## Language Support (语言支持)

- **Chinese (中文)**: `zh` (default)
- **English**: `en`

The application automatically detects the current time and provides contextually appropriate greetings in your chosen language.