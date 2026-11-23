import 'package:flutter/material.dart';

import 'pages/about_page.dart';
import 'pages/activity_log_page.dart';
import 'pages/detail_page.dart';
import 'pages/main_scaffold.dart';
import 'pages/profile_page.dart';
import 'pages/registration_page.dart';

void main() {
  runApp(const CampusNavigatorApp());
}

class CampusNavigatorApp extends StatelessWidget {
  const CampusNavigatorApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Campus Navigator',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.green),
        useMaterial3: true,
      ),
      initialRoute: '/',
      routes: {
        '/': (context) => const MainScaffold(),
        '/profile': (context) => const ProfilePage(),
        '/detail': (context) => const DetailPage(),
        '/form': (context) => const RegistrationPage(),
        '/about': (context) => const AboutPage(),
        '/activity': (context) => const ActivityLogPage(),
      },
    );
  }
}
