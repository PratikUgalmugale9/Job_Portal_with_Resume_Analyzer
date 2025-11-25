
import './App.css';
import {createTheme, MantineProvider } from '@mantine/core';
import '@mantine/core/styles.css';
import '@mantine/carousel/styles.css';
import '@mantine/tiptap/styles.css';
import '@mantine/dates/styles.css';
import '@mantine/notifications/styles.css';
import { Notifications } from '@mantine/notifications';
import { Provider } from 'react-redux';
import Store from './Store';
import AppRoutes from './Pages/AppRoutes';

function App() {
  const theme = createTheme({
    focusRing: "never",
    fontFamily: 'Poppins, sans-serif',
    primaryColor: 'modernBlue', // Changed to a modern blue color
    primaryShade: 4,
    colors: {
      'modernBlue': [
        '#e3f2fd', // Lightest shade
        '#bbdefb',
        '#90caf9',
        '#64b5f6',
        '#42a5f5',
        '#2196f3', // Primary shade
        '#1e88e5',
        '#1976d2',
        '#1565c0',
        '#0d47a1', // Darkest shade
      ],
      'modernGray': [
        '#fafafa', // Lightest shade
        '#f5f5f5',
        '#eeeeee',
        '#e0e0e0',
        '#bdbdbd',
        '#9e9e9e', // Primary shade
        '#757575',
        '#616161',
        '#424242',
        '#212121', // Darkest shade
      ],
      'brightSun': [
        '#fffbeb',
        '#fff3c6',
        '#ffe588',
        '#ffd149',
        '#ffbd20',
        '#f99b07',
        '#dd7302',
        '#b75006',
        '#943c0c',
        '#7a330d',
        '#461902',
      ],
      
    },
  });
  return (
    <Provider store={Store}>
    <MantineProvider defaultColorScheme="dark" theme={theme} >
       <Notifications  position="top-center" zIndex={2001} />
      <AppRoutes/>
    </MantineProvider>
    </Provider>
  );
}

export default App;
