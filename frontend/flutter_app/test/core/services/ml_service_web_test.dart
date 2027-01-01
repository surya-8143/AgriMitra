// The web app must show the backend's diagnosis and never make one up.
//
// Run with: flutter test test/core/services/ml_service_web_test.dart

import 'dart:convert';
import 'dart:typed_data';

import 'package:dio/dio.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:image_picker/image_picker.dart';
import 'package:flutter_app/core/api/api_client.dart';
import 'package:flutter_app/core/api/api_config.dart';
import 'package:flutter_app/core/api/diagnosis_api.dart';
import 'package:flutter_app/core/services/ml_service_web.dart';

/// Answers uploads with [answer], or throws [error], and records the upload.
class FakeApiClient extends Fake implements ApiClient {
  FakeApiClient({this.answer, this.error});

  final dynamic answer;
  final Object? error;
  Map<String, Object?>? upload;

  @override
  Future<Response> uploadFileBytes(
    String path, {
    required Uint8List bytes,
    required String filename,
    String? mimeType,
    String fieldName = 'file',
    Map<String, dynamic>? fields,
  }) async {
    upload = {
      'path': path,
      'bytes': bytes,
      'filename': filename,
      'mimeType': mimeType,
      'fieldName': fieldName,
    };
    if (error != null) throw error!;
    return Response(
      requestOptions: RequestOptions(path: path),
      statusCode: 200,
      data: answer,
    );
  }
}

/// What `POST /diagnosis/predict` returns, without the treatment texts.
Map<String, dynamic> backendAnswer({
  String disease = 'Tomato Early Blight',
  String diseaseId = 'tomato_early_blight',
  String severity = 'severe',
}) =>
    {
      'id': '5f0c2a8e-7d53-4f0e-9a53-3d1f0f7f6f11',
      'disease': disease,
      'disease_id': diseaseId,
      'severity': severity,
      'confidence': 0.9731,
      'treatment_steps': [
        {'step_number': 1, 'description': 'Remove infected leaves'},
      ],
      'model_used': 'mobilenet_plant_disease.h5',
    };

final _webServiceProvider = Provider<MLService>((ref) => MLService(ref));

/// Runs the web service's `predict()` against [api].
Future<Map<String, dynamic>> predictWith(FakeApiClient api, XFile photo) {
  final container = ProviderContainer(
    overrides: [apiClientProvider.overrideWithValue(api)],
  );
  addTearDown(container.dispose);
  return container.read(_webServiceProvider).predict(photo);
}

void main() {
  // A real 1x1 PNG, so that code which decodes the photo also runs normally.
  final photoBytes = base64Decode(
    'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==',
  );
  final photo = XFile.fromData(
    photoBytes,
    path: 'leaf.jfif',
    name: 'leaf.jfif',
    mimeType: 'image/jpeg',
  );

  group('Web diagnosis', () {
    test('shows exactly what the backend answered', () async {
      final answer = backendAnswer();

      final result = await predictWith(FakeApiClient(answer: answer), photo);

      for (final field in answer.keys) {
        expect(result[field], answer[field], reason: field);
      }
      expect(result['plant'], 'Tomato');
      expect(result['is_healthy'], isFalse);
    });

    test('uploads the photo with the type the browser reported', () async {
      final api = FakeApiClient(answer: backendAnswer());

      await predictWith(api, photo);

      expect(api.upload, {
        'path': ApiConfig.predict,
        'bytes': photoBytes,
        'filename': 'leaf.jfif',
        'mimeType': 'image/jpeg',
        'fieldName': 'file',
      });
    });

    test('sends no type when the browser does not know it', () async {
      final api = FakeApiClient(answer: backendAnswer());

      await predictWith(api, XFile.fromData(photoBytes, mimeType: ''));

      expect(api.upload!['mimeType'], isNull);
    });

    test('fails when the backend cannot be reached', () async {
      final api = FakeApiClient(
        error: DioException(
          requestOptions: RequestOptions(path: ApiConfig.predict),
          type: DioExceptionType.connectionError,
        ),
      );

      await expectLater(
        predictWith(api, photo),
        throwsA(isA<DioException>()),
      );
    });

    test('fails when the answer holds no diagnosis', () async {
      final incomplete = backendAnswer()..remove('disease');

      for (final answer in [incomplete, '<html>Starting up</html>', null]) {
        await expectLater(
          predictWith(FakeApiClient(answer: answer), photo),
          throwsA(isA<DiagnosisException>()),
          reason: '$answer',
        );
      }
    });

    test('shows a healthy plant as healthy', () async {
      // The backend has no "none" severity, so it calls healthy plants mild.
      final answer = backendAnswer(
        disease: 'Healthy Tomato',
        diseaseId: 'healthy_tomato',
        severity: 'mild',
      );

      final result = await predictWith(FakeApiClient(answer: answer), photo);

      expect(result['disease'], 'Healthy Tomato');
      expect(result['plant'], 'Tomato');
      expect(result['is_healthy'], isTrue);
      expect(result['severity'], 'none');
    });
  });

  group('Diagnosis history', () {
    test('names the plant of a healthy diagnosis', () {
      // History rows take the plant from the first part of the label.
      final row = normalizeDiagnosis(
        {'disease_id': 'healthy_tomato', 'plant': 'Healthy', 'severity': 'mild'},
      );

      expect(row['plant'], 'Tomato');
      expect(row['is_healthy'], isTrue);
      expect(row['severity'], 'none');
    });

    test('leaves a row without a label unchanged', () {
      final row = {'disease': 'Rust', 'disease_id': null, 'severity': 'mild'};

      expect(normalizeDiagnosis(row), row);
    });
  });
}
