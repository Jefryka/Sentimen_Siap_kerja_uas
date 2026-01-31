from google_play_scraper import Sort, reviews
import pandas as pd

def get_reviews():
    result, _ = reviews(
        'id.go.kemnaker.siapkerja',
        lang='id',
        country='id',
        sort=Sort.NEWEST,
        count=300
    )

    data = []
    for r in result:
        data.append({
            'review': r['content'],
            'rating': r['score']
        })

    df = pd.DataFrame(data)
    df.to_csv('dataset/siap_kerja_review.csv', index=False)
    print("Dataset berhasil disimpan")

if __name__ == "__main__":
    get_reviews()