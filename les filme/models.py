# This service uses a simple sqlite schema. Models are handled directly in SQL.
# Keep this file for future extension or SQLAlchemy mapping.

def describe():
	return {
		'tables': {
			'movies': ['id INTEGER PK', 'title TEXT', 'director TEXT', 'year INTEGER']
		}
	}

