# Shadow-X Steganography Tool

A hacker-themed steganography application built with Python and Tkinter for hiding secret messages within images.

## Features

- **Inject**: Hide secret messages in images using LSB (Least Significant Bit) steganography
- **Extract**: Retrieve hidden messages from steganographic images
- **Dispatch**: Send steganographic images via email
- **Password Protection**: Optional encryption for hidden messages
- **Modern UI**: Dark, cyberpunk-themed interface

## Recent Fixes

The following issues have been resolved:

### 1. Extraction Issues
- **Problem**: Delimiter '###END###' not found during extraction
- **Fix**: Improved bit extraction logic with better error handling
- **Added**: Bit extraction limits to prevent excessive processing
- **Added**: More detailed debugging information

### 2. Encryption/Decryption Robustness
- **Problem**: Potential issues with XOR operations on non-binary data
- **Fix**: Added validation for binary strings and better error handling
- **Added**: Improved password handling and bit validation

### 3. Debugging Tools
- **Added**: Test button in the Extract tab to verify steganography functionality
- **Added**: Detailed troubleshooting information in extraction output
- **Added**: Standalone test script (`test_steg.py`) for core functionality

## Usage Instructions

### Basic Workflow

1. **Start the Application**
   ```bash
   python st7.py
   ```

2. **Login/Register**
   - First time users will be prompted to register
   - Returning users can log in with their credentials

3. **Inject a Message**
   - Go to the "Inject" tab
   - Load an image (PNG or BMP recommended)
   - Enter your secret message
   - Set LSB depth (1-4 bits, higher = more capacity but visible artifacts)
   - Enter password (optional)
   - Click "Inject" to hide the message
   - Save the processed image as PNG

4. **Extract a Message**
   - Go to the "Extract" tab
   - Load the steganographic image
   - Set the same LSB depth used during injection
   - Enter the same password used during injection
   - Click "Decode Intel" to extract the message

### Important Notes

- **Image Format**: Always use PNG or BMP for reliable steganography. JPEG is lossy and will corrupt hidden data.
- **LSB Depth**: Must match exactly between injection and extraction
- **Password**: Must match exactly between injection and extraction (or both blank)
- **Image Size**: Larger images can hide longer messages
- **Test Function**: Use the "Test Steg" button to verify core functionality

### Troubleshooting

If extraction fails:

1. **Check Image Format**: Ensure you're using PNG or BMP
2. **Verify LSB Depth**: Must match between injection and extraction
3. **Check Password**: Must match exactly (case-sensitive)
4. **Use Correct Image**: Extract from the processed image, not the original
5. **Check Message Length**: Very long messages might exceed image capacity

### Testing

Run the test script to verify core functionality:
```bash
python test_steg.py
```

## Technical Details

- **LSB Steganography**: Uses least significant bits of pixel components
- **XOR Encryption**: Simple symmetric encryption for password protection
- **Threading**: GUI remains responsive during long operations
- **Error Handling**: Comprehensive error messages and debugging info

## Dependencies

- Python 3.6+
- tkinter (usually included with Python)
- PIL/Pillow
- numpy
- smtplib (for email functionality)

## File Structure

- `st7.py` - Main application
- `test_steg.py` - Test script for core functionality
- `user_data.json` - User credentials (created automatically)
- `project_info.html` - Project information page

## Security Notes

- This is a demonstration tool, not for high-security applications
- Password protection uses simple XOR encryption
- Always use PNG/BMP format for reliable data hiding
- Test thoroughly before using for important data 
## the video steg is newly included and on testing stage
 