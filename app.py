from flask import Flask,request,jsonify,send_from_directory
import os
app=Flask(__name__)
os.makedirs('uploads',exist_ok=True)
@app.route('/')
def index():
    return '<h2>Upload</h2><form action="/upload" method="post" enctype="multipart/form-data"><input type="file" name="file"/><input type="submit" value="Upload"/></form>'
@app.route('/upload',methods=['POST'])
def upload():
    f=request.files.get('file')
    if not f or f.filename=='':
        return jsonify({'error':'no file'}),400
    f.save(os.path.join('uploads',f.filename))
    return jsonify({'url':f'/uploads/{f.filename}'}),200
@app.route('/uploads/<fn>')
def serve(fn):
    return send_from_directory('uploads',fn)
if __name__=='__main__':
    app.run(host='0.0.0.0',port=5000)
