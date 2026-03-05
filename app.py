from flask import Flask, request, render_template, jsonify

import pandas as pd
import numpy as np
import neattext.functions as nfx
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from dashboard import getvaluecounts, getlevelcount, getsubjectsperlevel, yearwiseprofit
from chatbot_kb import get_response


app = Flask(__name__)

# ---------------------------------------------------------------------------
# Precompute at startup — avoids rebuilding the cosine matrix on every request
# ---------------------------------------------------------------------------
_df = None
_cosine_mat = None
_kpis = None


def get_precomputed():
    global _df, _cosine_mat, _kpis
    if _df is None:
        df = pd.read_csv('UdemyCleanedTitle.csv')
        df['Clean_title'] = df['course_title'].apply(nfx.remove_stopwords)
        df['Clean_title'] = df['Clean_title'].apply(nfx.remove_special_characters)
        cvmat = CountVectorizer().fit_transform(df['Clean_title'])
        _df = df
        _cosine_mat = cosine_similarity(cvmat)

        total_subs = int(df['num_subscribers'].sum())
        top_subject = df.groupby('subject')['num_subscribers'].sum().idxmax()
        top_course  = df.loc[df['num_subscribers'].idxmax(), 'course_title']
        top_course_subs = int(df['num_subscribers'].max())
        subject_counts = df.groupby('subject')['course_id'].count().to_dict()

        def fmt(n):
            if n >= 1_000_000: return f"{n/1_000_000:.1f}M"
            if n >= 1_000:     return f"{n/1_000:.1f}K"
            return str(n)

        _kpis = {
            'total_courses':   f"{len(df):,}",
            'total_subjects':  str(df['subject'].nunique()),
            'total_students':  fmt(total_subs),
            'top_subject':     top_subject,
            'top_course':      top_course[:45] + ('…' if len(top_course) > 45 else ''),
            'top_course_subs': fmt(top_course_subs),
            'subjects':        sorted(subject_counts.items(), key=lambda x: -x[1]),
        }
    return _df, _cosine_mat


def get_kpis():
    get_precomputed()
    return _kpis


def popularity_pct(num_subscribers):
    """Percentile rank of this course's subscribers across the full dataset."""
    df = _df
    rank = (df['num_subscribers'] < num_subscribers).mean()
    return int(round(rank * 100))


def recommend_course(df, title, cosine_mat, numrec):
    course_index = pd.Series(df.index, index=df['course_title']).drop_duplicates()
    index = course_index[title]
    scores = list(enumerate(cosine_mat[index]))
    sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)
    selected_course_index = [i[0] for i in sorted_scores[1:]]
    selected_course_score  = [i[1] for i in sorted_scores[1:]]
    rec_df = df.iloc[selected_course_index].copy()
    rec_df['Similarity_Score'] = selected_course_score
    return rec_df[['course_title', 'Similarity_Score', 'url', 'price',
                   'num_subscribers', 'level']].head(numrec)


def searchterm(term, df):
    result_df = df[df['course_title'].str.contains(term, case=False, na=False)]
    return result_df.sort_values(by='num_subscribers', ascending=False).head(6)


def build_coursemap(recdf):
    """Return list of dicts with title, url, popularity_pct, level."""
    results = []
    for _, row in recdf.iterrows():
        results.append({
            'title':      row['course_title'],
            'url':        row['url'],
            'popularity': popularity_pct(int(row['num_subscribers'])),
            'level':      row.get('level', ''),
        })
    return results


@app.route('/', methods=['GET', 'POST'])
def hello_world():
    kpis = get_kpis()
    if request.method == 'POST':
        titlename = request.form.get('course', '').strip()
        df, cosine_mat = get_precomputed()
        try:
            recdf = recommend_course(df, titlename, cosine_mat, 6)
            courses = build_coursemap(recdf)
            if courses:
                return render_template('index.html', courses=courses,
                                       coursename=titlename, showtitle=True, kpis=kpis)
            return render_template('index.html', showerror=True,
                                   coursename=titlename, kpis=kpis)
        except Exception:
            resultdf = searchterm(titlename, df)
            courses = build_coursemap(resultdf)
            if courses:
                return render_template('index.html', courses=courses,
                                       coursename=titlename, showtitle=True, kpis=kpis)
            return render_template('index.html', showerror=True,
                                   coursename=titlename, kpis=kpis)

    return render_template('index.html', kpis=kpis)


@app.route('/dashboard')
def dashboard():
    df = pd.read_csv('UdemyCleanedTitle.csv')
    valuecounts      = getvaluecounts(df)
    levelcounts      = getlevelcount(df)
    subjectsperlevel = getsubjectsperlevel(df)
    yearwiseprofitmap, subscriberscountmap, profitmonthwise, monthwisesub = yearwiseprofit(df)
    return render_template('dashboard.html',
                           valuecounts=valuecounts,
                           levelcounts=levelcounts,
                           subjectsperlevel=subjectsperlevel,
                           yearwiseprofitmap=yearwiseprofitmap,
                           subscriberscountmap=subscriberscountmap,
                           profitmonthwise=profitmonthwise,
                           monthwisesub=monthwisesub)


@app.route('/api/chat', methods=['POST'])
def chat():
    message = (request.json or {}).get('message', '').strip()
    if not message:
        return jsonify({'response': "Please type a question!"})
    return jsonify({'response': get_response(message)})


if __name__ == '__main__':
    app.run(debug=True)
