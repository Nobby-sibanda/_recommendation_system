import pandas as pd


def getvaluecounts(df):
    return {str(k): int(v) for k, v in df['subject'].value_counts().items()}


def getlevelcount(df):
    return {str(k): int(v) for k, v in df.groupby(['level'])['num_subscribers'].count().items()}


def getsubjectsperlevel(df):
    counts = df.groupby(['subject'])['level'].value_counts()
    return {f"{k[0]}_{k[1]}": int(v) for k, v in counts.items()}


def yearwiseprofit(df):

    df['price'] = pd.to_numeric(
        df['price'].astype(str).str.replace('TRUE|Free|True', '0', regex=True),
        errors='coerce'
    ).fillna(0)
    df['profit'] = df['price'] * df['num_subscribers']

    # Converting the time column to year,month,day and many more

    df['published_date'] = df['published_timestamp'].apply(
        lambda x: x.split('T')[0])

    # dropping of that index which has '3 hours' as time

    df = df.drop(df.index[2066])

    # converting the published date to pandas datetime object

    df['published_date'] = pd.to_datetime(
        df['published_date'], format="%Y-%m-%d")

    df['Year'] = df['published_date'].dt.year

    df['Month'] = df['published_date'].dt.month

    df['Day'] = df['published_date'].dt.day

    df['Month_name'] = df['published_date'].dt.month_name()

    profitmap       = {str(k): float(v) for k, v in df.groupby(['Year'])['profit'].sum().items()}
    subscribersmap  = {str(k): int(v)   for k, v in df.groupby(['Year'])['num_subscribers'].sum().items()}
    profitmonthwise = {str(k): float(v) for k, v in df.groupby(['Month_name'])['profit'].sum().items()}
    monthwisesub    = {str(k): int(v)   for k, v in df.groupby(['Month_name'])['num_subscribers'].sum().items()}

    return profitmap, subscribersmap, profitmonthwise, monthwisesub
