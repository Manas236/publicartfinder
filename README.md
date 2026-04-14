# PublicArtFinder

This project is a command-line web scraper designed to discover and catalog public art installations within a specified city or region. Users can input a city name, and the scraper will search local government websites, arts organization pages, and reputable art blogs that list public art. It will extract information such as the artwork's title, artist, location (address or coordinates if available), a brief description, and a link to an image or gallery. The gathered data will be stored in a simple CSV file or an SQLite database for easy querying and offline access. This tool can be invaluable for tourists, art enthusiasts, urban planners, and community organizers who want to explore or document the public art landscape of a particular area. It avoids complex APIs and frontend interactions, focusing solely on extracting publicly available web content.

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Modules](#modules)
- [Future Work](#future-work)
- [License](#license)

## Installation

```bash
git clone <repo-url>
cd publicartfinder
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Run the main entry point to start PublicArtFinder.

## Project Structure

```
├── main.py
├── scraper.py
├── data_storage.py
├── utils.py
├── config_manager.py
├── reporting.py
├── html_parser.py
├── url_generator.py
├── requirements.txt
└── README.md
```

## Modules

- **cli**: Core module for cli functionality.
- **core**: Core module for core functionality.
- **data**: Core module for data functionality.
- **utils**: Core module for utils functionality.

## Future Work

- [ ] Add comprehensive test suite
- [ ] Implement CI/CD pipeline
- [ ] Add Docker support
- [ ] Improve error handling and edge cases
- [ ] Add configuration documentation
- [ ] Performance optimization

## License

This project is licensed under the MIT License.
