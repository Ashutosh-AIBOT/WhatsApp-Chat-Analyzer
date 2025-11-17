import re
import pandas as pd

def preprocess(data):
    # Regex pattern to detect date and time
    pattern = r'\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}(?:\s?[apAP][mM])?\s-\s'

    # Split messages and extract dates
    messages = re.split(pattern, data)[1:]
    dates = re.findall(pattern, data)

    # Create DataFrame
    df = pd.DataFrame({'user_messages': messages, 'messages_date': dates})

    # Convert to datetime
    df['messages_date'] = pd.to_datetime(df['messages_date'], format='%d/%m/%y, %I:%M %p - ', errors='coerce')
    df.rename(columns={'messages_date': 'date'}, inplace=True)

    # Extract users and messages
    users = []
    msgs = []

    for msg in df['user_messages']:
        split_msg = re.split(r'^([^:]+):\s', msg, maxsplit=1)
        if len(split_msg) == 3:
            users.append(split_msg[1])
            msgs.append(split_msg[2])
        else:
            users.append('group_notification')
            msgs.append(msg)

    if len(users) == len(df) and len(msgs) == len(df):
        df['user'] = users
        df['message'] = msgs
        df.drop(columns=['user_messages'], inplace=True)
    else:
        print("❌ Error: List lengths do not match DataFrame rows. Please inspect the data.")
        return None

    # Add additional time-related columns
    df['only_date'] = df['date'].dt.date
    df['year'] = df['date'].dt.year
    df['month_num'] = df['date'].dt.month
    df['month'] = df['date'].dt.month_name()
    df['day'] = df['date'].dt.day
    df['day_name'] = df['date'].dt.day_name()
    df['hour'] = df['date'].dt.hour
    df['minute'] = df['date'].dt.minute


    period = []
    for hour in df[['day_name', 'hour']]['hour']:
        if hour == 23:
            period.append(str(hour) + "-" + str('00'))
        elif hour == 0:
            period.append(str('00') + "-" + str(hour + 1))
        else:
            period.append(str(hour) + "-" + str(hour + 1))

    df['period'] = period


    return df

#
# # --- Load and process the file ---
# with open('WhatsApp Chat with Aryan Bhai.txt', 'r', encoding='utf-8') as f:
#     data = f.read()
#
# # Preprocess and get DataFrame
# df = preprocess(data)
#
# # Optional: Preview
# if df is not None:
#     print("✅ DataFrame preview:")
#     print(df.head())
