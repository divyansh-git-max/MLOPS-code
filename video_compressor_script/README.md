# Video(.mp4) compression Script

* It will compress the video footage upto 20% of its orginal size, for example: if a video size is 100mb then this script will compress that video footage into 20mb.

* The compression ratio can be adjusted by changing the parameter value of the parameter **compression_ratio** in the function.

* For Testing this script you will have to install ffmpeg in your system and this is the library used for transode, encode, decode the video and audio format files. It's a python based library.

### Run this command in your terminal

```sh
pip install ffmpeg-python
```
----------------------------------------------------------------

Download the ffmpeg library in your system

* Yes, you have to do two things one terminal command and another one is to download the library itself then the script will work

* Now, congrats you have done these steps its time to test this script, Now what you have to do is that

```sh
 final=compress_video('') #<-- specify file path here
```

* You have to specify this path of the video file (.mp4) format, and logs and compressed folder will be automatically created. In that you will get your compressed version of that video format.

