import 'dart:convert';
import 'package:http/http.dart' as http;
import '../core/constants.dart';

class ApiService {
  static Future<bool> sendSOS(double lat, double lng) async {
    try {
      final response = await http.post(
        Uri.parse('${AppConstants.apiBaseUrl}/sos/alert'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'latitude': lat,
          'longitude': lng,
        }),
      );
      return response.statusCode == 200;
    } catch (e) {
      print('Error sending SOS: $e');
      return false;
    }
  }
}
