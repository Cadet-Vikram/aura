import 'package:flutter/material.dart';
import '../report/report_screen.dart';
import '../../data/api_service.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Dashboard'),
        actions: [
          IconButton(icon: const Icon(Icons.notifications), onPressed: () {}),
        ],
      ),
      body: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            _buildSOSButton(context),
            const SizedBox(height: 24),
            Expanded(
              child: GridView.count(
                crossAxisCount: 2,
                crossAxisSpacing: 16,
                mainAxisSpacing: 16,
                children: [
                  _buildMenuCard(
                    context,
                    icon: Icons.camera_alt,
                    label: 'Report Child',
                    color: Colors.blue.shade100,
                    onTap: () {
                       Navigator.push(
                        context,
                        MaterialPageRoute(builder: (context) => const ReportScreen()),
                      );
                    },
                  ),
                  _buildMenuCard(
                    context,
                    icon: Icons.search,
                    label: 'Missing Alerts',
                    color: Colors.orange.shade100,
                    onTap: () {},
                  ),
                  _buildMenuCard(
                    context,
                    icon: Icons.info,
                    label: 'Safety Tips',
                    color: Colors.green.shade100,
                    onTap: () {},
                  ),
                  _buildMenuCard(
                    context,
                    icon: Icons.phone,
                    label: 'Helplines',
                    color: Colors.purple.shade100,
                    onTap: () {},
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildSOSButton(BuildContext context) {
    return ElevatedButton.icon(
      onPressed: () async {
        // Trigger SOS
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(content: Text('SENDING SOS ALERT...')),
        );
        // Mock location for demo
        bool success = await ApiService.sendSOS(12.9716, 77.5946);
        if (context.mounted) {
           ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(content: Text(success ? 'SOS SENT TO AUTHORITIES!' : 'SOS Failed. Retrying...')),
          );
        }
      },
      icon: const Icon(Icons.warning_amber_rounded, size: 32, color: Colors.white),
      label: const Text('SOS EMERGENCY', style: TextStyle(fontSize: 18, color: Colors.white)),
      style: ElevatedButton.styleFrom(
        backgroundColor: Colors.red,
        padding: const EdgeInsets.symmetric(vertical: 20),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
      ),
    );
  }

  Widget _buildMenuCard(BuildContext context,
      {required IconData icon, required String label, required Color color, required VoidCallback onTap}) {
    return GestureDetector(
      onTap: onTap,
      child: Container(
        decoration: BoxDecoration(
          color: color,
          borderRadius: BorderRadius.circular(16),
        ),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(icon, size: 48, color: Colors.black54),
            const SizedBox(height: 8),
            Text(label, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold)),
          ],
        ),
      ),
    );
  }
}
