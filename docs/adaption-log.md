# Adaption log

## Attempt 2026-12-10T12:09:34.223962+00:00
- Auth OK, datasets list returned: SyncCursor[DatasetListResponse](next_cursor=None, datasets=[DatasetListResponse(dataset_id='2182f71c-6b4b-429d-91b6-cd51e3c5dafa', name='hindi_student_queries', status='succeeded', updated_at=datetime.datetime(2026, 12, 5, 6, 41, 8, 887000, tzinfo=datetime.timezone.utc), created_at=datetime.datetime
- BLOCKER create/upload: BadRequestError: Error code: 400 - {'statusCode': 400, 'error': 'Bad Request', 'message': 'source.file_format is required unless name ends in a supported extension (csv, json, jsonl, parquet, pdf, docx, pptx, xlsx, html, zip, txt), source.name must be longer than or equal to 1 characters, source.name must be a string', 'details': {'errors': ['source.file_format is required unless name ends in a supported extension (csv, json, jsonl, parquet, pdf, docx, pptx, xlsx, html, zip, txt)', 'source.name must be longer than or equal to 1 characters', 'source.name must be a string']}}

## Attempt 2026-12-10T12:09:39.953538+00:00
- Auth OK, datasets list returned: SyncCursor[DatasetListResponse](next_cursor=None, datasets=[DatasetListResponse(dataset_id='2182f71c-6b4b-429d-91b6-cd51e3c5dafa', name='hindi_student_queries', status='succeeded', updated_at=datetime.datetime(2026, 12, 5, 6, 41, 8, 887000, tzinfo=datetime.timezone.utc), created_at=datetime.datetime
- create (upload instructions): DatasetCreateResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', upload_instructions=UploadInstructions(url='<presigned-upload-url-redacted>
- urls found: ['<presigned-upload-url-redacted>
- presigned PUT status 200
- dataset id candidate: a52331d2-7227-4525-9676-4c1b95f938ae
- status poll 0: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- status poll 1: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- status poll 2: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- status poll 3: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- status poll 4: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- status poll 5: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- status poll 6: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- status poll 7: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- status poll 8: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- status poll 9: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- status poll 10: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- status poll 11: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- BLOCKER create/upload: ConflictError: Error code: 409 - {'statusCode': 409, 'error': 'Conflict', 'message': 'Dataset is still being imported. Poll GET /datasets/{dataset_id}/status and wait until row_count is populated (or status is "failed") before starting a run.'}

## Poll 2026-12-10T12:14:01.507533+00:00
- poll 0: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 1: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 2: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 3: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 4: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 5: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 6: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 7: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 8: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 9: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 10: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 11: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 12: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 13: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 14: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 15: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 16: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- poll 17: DatasetGetStatusResponse(dataset_id='a52331d2-7227-4525-9676-4c1b95f938ae', status='pending', row_count=None, progress=None, error_data=None)
- adapt estimate blocker: ConflictError: Error code: 409 - {'statusCode': 409, 'error': 'Conflict', 'message': 'Dataset is still being imported. Poll GET /datasets/{dataset_id}/status and wait until row_count is populated (or status is "failed") before starting a run.'}
