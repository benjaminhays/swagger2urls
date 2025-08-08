#!/usr/bin/env python3
"""
(c) 2025 Benjamin Hays - swagger2urls.py
This script fetches Swagger API documentation and extracts URLs from it.
"""

import requests
import json
import argparse
import re
import genanki
import random

parser = argparse.ArgumentParser(description='Fetch Swagger API documentation and extract URLs.')
parser.add_argument('url', type=str, help='The URL of the Swagger API documentation')
parser.add_argument('--output', type=str, help='Output file to save the extracted URLs', default='extracted_urls.txt')
parser.add_argument('--replace-domain', type=str, help='Replace domain in the extracted URLs', default=None)
parser.add_argument('--verbose', action='store_true', default=False, help='Enable verbose output (contains summary of URLs)')
parser.add_argument('--wfuzz', action='store_true', default=False, help='Replace parameters with FUZZ in the output')
parser.add_argument('--methods', action='store_true', default=False, help='Include HTTP methods in the output')
parser.add_argument('--anki', action='store_true', default=False, help='Create Anki cards for each URL')

args = parser.parse_args()

swagger_url = args.url
if swagger_url.endswith('.json'):
    # JSON format
    try:
        response = requests.get(swagger_url)
        response.raise_for_status()  # Raise an error for bad responses
        swagger_data = response.json()
        
        urls = []
        if 'paths' in swagger_data:
            for path, methods in swagger_data['paths'].items():
                for method, details in methods.items():
                    if 'operationId' in details:
                        url = f"{swagger_url.split('/')[0]}//{swagger_url.split('/')[2]}{path}"
                        summary = details.get('summary', '')
                        urls.append((method.upper(), url, summary))
        
        if urls:
            print("Extracted URLs:")
            seen = []
            with open(args.output, 'w') as f:
                for method, url, summary in urls:
                    if args.replace_domain:
                        url = url.replace(swagger_url.split('/')[2], args.replace_domain)
                    if args.wfuzz:
                        url = re.sub(r'\{[^}]+\}', 'FUZZ', url)
                    
                    if args.verbose and summary:
                        output_line = f"{method}: {url} - {summary}" if args.methods else f"{url} - {summary}"
                    else:
                        output_line = f"{method}: {url}" if args.methods else url
                    
                    if args.methods:
                        print(output_line)
                        f.write(f"{output_line}\n")
                    else:
                        if url not in seen:
                            seen.append(url)
                            print(output_line)
                            f.write(f"{output_line}\n")
                
                print(f"URLs saved to {args.output}")
                f.close()
            if args.anki:
                # Create Anki cards
                new_deck = genanki.Deck(
                    random.randrange(1 << 30, 1 << 31),
                    'Swagger API URLs'
                )
                for method, url, summary in urls:
                    my_note = genanki.Note(
                        model=genanki.Model(
                            random.randrange(1 << 30, 1 << 31),
                            'Simple Model',
                            fields=[
                                {'name': 'Method'},
                                {'name': 'URL'},
                                {'name': 'Summary'},
                            ],
                            templates=[
                                {
                                    'name': 'Card 1',
                                    'qfmt': args.replace_domain if args.replace_domain else swagger_url.split('/')[2] + ' -- {{Summary}}',
                                    'afmt': '{{FrontSide}}<hr id="answer">{{Method}}: {{URL}}',
                                },
                            ],
                        ),
                        fields=[method, url, summary]
                    )
                    new_deck.add_note(my_note)
                genanki.Package(new_deck).write_to_file('swagger_api_urls.apkg')
                print("Anki deck created: swagger_api_urls.apkg")
        else:
            print("No URLs found in the Swagger documentation.")
    
    except requests.RequestException as e:
        print(f"Error fetching Swagger documentation: {e}")
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON: {e}")
elif swagger_url.endswith('.yaml') or swagger_url.endswith('.yml'):
    # YAML format
    raise NotImplementedError("YAML format is not yet supported.")
else:
    raise ValueError("Unsupported file format. Please provide a URL ending with .json, .yaml, or .yml.")