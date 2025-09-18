#!/usr/bin/env python3

from typing import Dict, Any

class MockTranslationAPI:
    
    def __init__(self):
        # Predefined translations for testing
        self.translations = {
            'apple': 'manzana',
        }
    
    def get_translation(self, word: str) -> Dict[str, Any]:

        # Check if translation exists
        if word in self.translations:
            translation = self.translations[word]
            return {
                'status_code': 200,
                'translation': translation,
            }
        else:
            return {
                'status_code': 404,
                'error': 'Not Found',
                'message': f'Translation not found for "{word}"'
            }
