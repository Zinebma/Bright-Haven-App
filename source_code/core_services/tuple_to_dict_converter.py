# Below is a helper function that changes database rows from tuples into dictionaries
# It runs before the data_analysis functions use the data

def tuples_to_dict(rows):
    mood_logs = []
    for row in rows:
        timestamp = row[0]
        mood_rating = row[1]
        keywords = row[2]
        user_id = row[3]

        mood_logs.append({
            'timestamp': timestamp,
            'rating': mood_rating,
            'keywords': keywords,
            'user_id': user_id,
        })

    return mood_logs