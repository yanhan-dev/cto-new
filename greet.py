#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import datetime

def get_greeting(language='zh', name=None):
    """
    Get a greeting message in the specified language.
    
    Args:
        language (str): Language code ('zh' for Chinese, 'en' for English)
        name (str): Optional name to include in greeting
    
    Returns:
        str: Formatted greeting message
    """
    greetings = {
        'zh': {
            'hello': '你好',
            'good_morning': '早上好',
            'good_afternoon': '下午好', 
            'good_evening': '晚上好',
            'welcome': '欢迎'
        },
        'en': {
            'hello': 'Hello',
            'good_morning': 'Good morning',
            'good_afternoon': 'Good afternoon',
            'good_evening': 'Good evening', 
            'welcome': 'Welcome'
        }
    }
    
    current_hour = datetime.datetime.now().hour
    
    if 5 <= current_hour < 12:
        greeting_key = 'good_morning'
    elif 12 <= current_hour < 18:
        greeting_key = 'good_afternoon'
    elif 18 <= current_hour < 22:
        greeting_key = 'good_evening'
    else:
        greeting_key = 'hello'
    
    greeting = greetings.get(language, greetings['zh'])[greeting_key]
    
    if name:
        if language == 'zh':
            return f"{greeting}，{name}！"
        else:
            return f"{greeting}, {name}!"
    
    return f"{greeting}！" if language == 'zh' else f"{greeting}!"

def main():
    """Main function to handle command line arguments and display greeting."""
    language = 'zh'  # Default to Chinese
    name = None
    
    if len(sys.argv) > 1:
        if sys.argv[1] in ['zh', 'en']:
            language = sys.argv[1]
            if len(sys.argv) > 2:
                name = sys.argv[2]
        else:
            name = sys.argv[1]
            if len(sys.argv) > 2 and sys.argv[2] in ['zh', 'en']:
                language = sys.argv[2]
    
    greeting = get_greeting(language, name)
    print(greeting)
    
    # Also print welcome message
    welcome_msg = get_greeting(language).replace(
        get_greeting(language).split('！')[0] if language == 'zh' else get_greeting(language).split('!')[0], 
        '欢迎' if language == 'zh' else 'Welcome'
    )
    if name:
        if language == 'zh':
            print(f"欢迎使用问候程序，{name}！")
        else:
            print(f"Welcome to the greeting program, {name}!")
    else:
        print("欢迎使用问候程序！" if language == 'zh' else "Welcome to the greeting program!")

if __name__ == "__main__":
    main()