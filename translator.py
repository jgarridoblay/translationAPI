#!/usr/bin/env python3
import time
import sys

from translation_api import (
    MockTranslationAPI,
)

class Tee:
    def __init__(self, *files):
        self.files = files
    def write(self, obj):
        for f in self.files:
            f.write(obj)
            f.flush()
    def flush(self):
        for f in self.files:
            f.flush()

original_word = "apple"
translated_word = "manzana"

def demo():
    mock_api = MockTranslationAPI()
    
    print("\n" + "="*29)
    print("Translation test")
    print(f"Enter 'quit' to exit, {original_word} for testing")
    print("-" * 50)
    
    # Available translations
    available_translations = [
        f" {original_word} () → man {translated_word}",
    ]
    
    while True:
        try:
            user_input = input(f"\nEnter a word (e.g.,  {original_word}): ")
            
            if user_input == 'quit':
                break
            
            response = mock_api.get_translation(user_input)
            
            if response.get('status_code') == 200:
                print(f"✅ Translation: {user_input} → {response.get('translation')}")
            else:
                print(f"❌ Error: {response.get('message', 'Unknown error')}")
                
        except KeyboardInterrupt:
            print("\n\nDemo interrupted.")
            break
    
    print("Demo completed!")

def demo_error_handling():
    mock_api = MockTranslationAPI()

    print("\n" + "="*29)
    print("Error Cases")
    print("="*29)
    
    error_cases = [
        ("", "Empty word"),
        ("asdf", "Error word")
    ]

    print("Testing error cases:")
    
    for word, description in error_cases:
        response = mock_api.get_translation(word)
        status_code = response.get('status_code', 0)
        error_msg = response.get('message', 'No error message')
        print(f"{description:20}: HTTP {status_code} - {error_msg}")

def demo_performance_testing():
    mock_api = MockTranslationAPI()

    print("\n" + "="*29)
    print("Performance Testing")
    print("="*29)
    
    # Test different request volumes
    test_volumes = [10, 50, 100]
    
    for volume in test_volumes:
        print(f"\nTesting {volume} requests:")
        print("-" * 29)
        
        start_time = time.time()
        successful_requests = 0
        
        for i in range(volume):
            response = mock_api.get_translation(original_word)
            if response.get('status_code') == 200:
                successful_requests += 1
        
        end_time = time.time()
        duration = end_time - start_time
        requests_per_second = volume / duration if duration > 0 else 0
        
        print(f"Volume: {volume} requests")
        print(f"Duration: {duration:.3f}s")
        print(f"Success rate: {successful_requests}/{volume} ({successful_requests/volume*100:.1f}%)")
        print(f"Throughput: {requests_per_second:.1f} req/s")

def demo_client_success():

    print("\n" + "="*29)
    print("Testing success Cases")
    print("="*29)

    mock_api = MockTranslationAPI()
    response = mock_api.get_translation(original_word)
    assert response.get('status_code') == 200, "Status not matching"
    print("Correct Status ✅")
    assert response['translation'] == "manzana", f"Translated word not matching:  {response['translation']}"
    print("Correct Translation ✅")

    print("Success Cases done")
    print("="*29)

def main():
    print("Translation API!!!")
    demo_error_handling()
    demo_performance_testing()
    demo_client_success()
    demo()

if __name__ == "__main__":
    original_stdout = sys.stdout

    with open("report.txt", "w") as f:
        sys.stdout = Tee(original_stdout, f)
        main()

    sys.stdout = original_stdout