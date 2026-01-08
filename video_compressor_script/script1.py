import os
import logging
import ffmpeg

log_dir = 'logs'
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

log_file = os.path.join(log_dir, 'movie.log')
logging.basicConfig(filename=log_file, level=logging.INFO)

def compress_video(video_full_path, two_pass=False, filename_suffix='cps_',compression_ratio=0.2):
    compressed_dir = 'compressed'
    if not os.path.exists(compressed_dir):
        os.makedirs(compressed_dir)

    video_size=os.path.getsize(video_full_path) #bytes
    size_upper_bound=video_size*compression_ratio
    print(size_upper_bound)
    base_filename = os.path.basename(video_full_path)       
    file_stem, _ = os.path.splitext(base_filename)            

    extension = '.mp4'
    output_file_name = os.path.join(compressed_dir, file_stem + filename_suffix + extension)

    total_bitrate_lower_bound = 11000  # 11 kbps
    min_audio_bitrate = 32000  # 32 kbps
    max_audio_bitrate = 256000  # 256 kbps
    min_video_bitrate = 100000  # 100 kbps

    try:
        probe = ffmpeg.probe(video_full_path)
        logging.info(probe)

        duration = float(probe['format']['duration']) #seconds

        audio_stream = next((s for s in probe['streams'] if s['codec_type'] == 'audio'), None)
        audio_bitrate = float(audio_stream['bit_rate']) if audio_stream and 'bit_rate' in audio_stream else 0
        
        target_total_bitrate = (size_upper_bound * 8) / (1.073741824 * duration)
        if target_total_bitrate < total_bitrate_lower_bound:
            logging.info('Bitrate is extremely low! Stop compress!')
            return False

        # Best min size, in kB.
        best_min_size = (min_audio_bitrate + min_video_bitrate) * (1.073741824 * duration) / (8 * 1024)
        if size_upper_bound < best_min_size:
            logging.info('Quality not good! Recommended minimum size: %s KB.', '{:,}'.format(int(best_min_size)))
            return False

        # target audio bitrate, in bps
        if 10 * audio_bitrate > target_total_bitrate:
            audio_bitrate = target_total_bitrate / 10
            if audio_bitrate < min_audio_bitrate < target_total_bitrate:
                audio_bitrate = min_audio_bitrate
            elif audio_bitrate > max_audio_bitrate:
                audio_bitrate = max_audio_bitrate

        # Target video bitrate, in bps.
        video_bitrate = target_total_bitrate - audio_bitrate
        if video_bitrate < 1000:
            logging.info('Bitrate %s is extremely low! Stop compress.', video_bitrate)
            return False
        
        if video_bitrate < min_video_bitrate:
            raise ValueError("Target size too small — results in unacceptably low video quality.")

        i = ffmpeg.input(video_full_path)
        if two_pass:
            ffmpeg.output(i, os.devnull,
                          **{'c:v': 'libx264', 'b:v': video_bitrate, 'pass': 1, 'f': 'mp4'}
                          ).overwrite_output().run()
            ffmpeg.output(i, output_file_name,
                          **{'c:v': 'libx264', 'b:v': video_bitrate, 'pass': 2, 'c:a': 'aac', 'b:a': audio_bitrate}
                          ).overwrite_output().run()
        else:
            ffmpeg.output(i, output_file_name,
                          **{'c:v': 'libx264', 'b:v': video_bitrate, 'c:a': 'aac', 'b:a': audio_bitrate}
                          ).overwrite_output().run()

        if os.path.getsize(output_file_name) <= size_upper_bound * 1024:
            return output_file_name
        elif os.path.getsize(output_file_name) < os.path.getsize(video_full_path):  
            return compress_video(output_file_name, two_pass=two_pass, filename_suffix=filename_suffix, compression_ratio=compression_ratio)
        else:
            return False
    except FileNotFoundError as e:
        logging.error('Error Occured While Compressing Video %s', e)
        return False

if __name__=='__main__':
    final=compress_video('') #<-- specify file path here
    print(final)



#compressed file you will get into compress folder 

# pip install ffmpeg-python and ffmpeg library also


