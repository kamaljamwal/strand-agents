import boto3
import time
import uuid
import requests
from moviepy.editor import VideoFileClip
from strands import tool
import os
import tempfile
from typing import Optional
from config import settings

@tool
def transcribe_video_from_s3(video_bucket: str, video_key: str, trans_bucket: Optional[str] = None) -> str:
    """
    Downloads a video from S3, transcribes its audio, and returns the text.

    Args:
        video_bucket (str): The S3 bucket where the video is located.
        video_key (str): The key of the video file in the S3 bucket.
        trans_bucket (Optional[str]): The S3 bucket for the transcription process. 
                                             If not provided, uses the default from settings.

    Returns:
        str: The transcribed text of the video, or an error message.
    """
    # Use the provided bucket or fall back to the one from settings
    trans_bucket = trans_bucket or settings.TRANSCRIPTION_BUCKET
    if not trans_bucket:
        return "Error: Transcription bucket is not specified and not configured in .env file."

    s3_client = boto3.client('s3')
    transcribe_client = boto3.client('transcribe')

    with tempfile.TemporaryDirectory() as temp_dir:
        local_video_path = os.path.join(temp_dir, os.path.basename(video_key))
        local_audio_path = os.path.join(temp_dir, 'audio.wav')
        job_name = f"transcription-job-{uuid.uuid4()}"

        try:
            # 1. Download video from S3
            print(f"Downloading s3://{video_bucket}/{video_key}...")
            s3_client.download_file(video_bucket, video_key, local_video_path)

            # 2. Extract audio from video
            print("Extracting audio...")
            video_clip = VideoFileClip(local_video_path)
            video_clip.audio.write_audiofile(local_audio_path)

            # 3. Upload audio to S3 for transcription
            audio_s3_key = f"audio-for-transcription/{job_name}.wav"
            print(f"Uploading audio to s3://{trans_bucket}/{audio_s3_key}...")
            s3_client.upload_file(local_audio_path, trans_bucket, audio_s3_key)

            # 4. Start transcription job
            audio_uri = f"s3://{trans_bucket}/{audio_s3_key}"
            print(f"Starting transcription job: {job_name}...")
            transcribe_client.start_transcription_job(
                TranscriptionJobName=job_name,
                LanguageCode='en-US',  # Or another supported language code
                Media={'MediaFileUri': audio_uri}
            )

            # 5. Wait for transcription job to complete
            while True:
                status = transcribe_client.get_transcription_job(TranscriptionJobName=job_name)
                job_status = status['TranscriptionJob']['TranscriptionJobStatus']
                if job_status in ['COMPLETED', 'FAILED']:
                    break
                print("Transcription in progress...")
                time.sleep(15)

            if job_status == 'FAILED':
                return f"Error: Transcription job failed. Reason: {status['TranscriptionJob']['FailureReason']}"

            # 6. Get and return transcription text
            transcript_uri = status['TranscriptionJob']['Transcript']['TranscriptFileUri']
            response = requests.get(transcript_uri)
            transcript_json = response.json()
            return transcript_json['results']['transcripts'][0]['transcript']

        except Exception as e:
            return f"An error occurred during the video transcription process: {e}"

        finally:
            # 7. Clean up the audio file from S3
            try:
                s3_client.delete_object(Bucket=trans_bucket, Key=audio_s3_key)
                print(f"Cleaned up s3://{trans_bucket}/{audio_s3_key}")
            except Exception as e:
                print(f"Could not clean up S3 object: {e}")
