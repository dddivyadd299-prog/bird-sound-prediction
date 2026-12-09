# Bird Sound Identifier

Web app that identifies a bird from its sound. Upload a recording and the app predicts the bird species, then shows an image and details of the bird from Wikipedia.

## How it works
- Audio features (MFCC) are extracted with librosa
- A Random Forest classifier predicts the species
- Bird image and details are fetched from the Wikipedia API
- Built with Streamlit

## Important note
This is a small demo. The model was trained on only a handful of recordings from Wikimedia Commons (6 recordings across 4 species), so its predictions are not reliable. Accuracy figures on a dataset this small are not meaningful. With a larger dataset (for example from Xeno-canto) the same pipeline can be retrained.

## Project files
- data.py : downloads sample recordings from Wikimedia Commons
- train.py : extracts features and trains the model
- app.py : Streamlit web app

## Run
pip install -r requirements.txt
python data.py
python train.py
streamlit run app.py
